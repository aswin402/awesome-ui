#!/usr/bin/env python3
"""Validate data/resources.json and generate README.md + docs/*.md.

Usage:
    python3 scripts/generate_readme.py          # Regenerate README.md and docs/
    python3 scripts/generate_readme.py --check  # Verify all generated docs are in sync (CI)
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "resources.json"
README_FILE = ROOT / "README.md"
DOCS_DIR = ROOT / "docs"
SCHEMA_FILE = DOCS_DIR / "SCHEMA.md"
ARCH_FILE = DOCS_DIR / "ARCHITECTURE.md"

FORBIDDEN_QUERY_PREFIXES = ("utm_",)
FORBIDDEN_QUERY_KEYS = {"srsltid", "login-source", "login-new", "chat_enter_method"}


def validate_data(data: dict) -> list[str]:
    errors: list[str] = []
    required_top = ["title", "repo_name", "github_user", "tagline", "about", "legend", "categories", "items"]
    for key in required_top:
        if key not in data or not data[key]:
            errors.append(f"Missing or empty top-level field: {key}")
    if errors:
        return errors

    legend_keys = {entry["key"] for entry in data["legend"]}
    cat_ids = {cat["id"] for cat in data["categories"]}
    seen_urls: dict[str, str] = {}

    for idx, item in enumerate(data["items"]):
        prefix = f"items[{idx}] ({item.get('name', 'unnamed')})"
        for field in ("name", "url", "description", "category"):
            if not item.get(field) or not isinstance(item[field], str) or not item[field].strip():
                errors.append(f"{prefix}: missing or invalid '{field}'")

        url = item.get("url", "").strip()
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            errors.append(f"{prefix}: invalid URL '{url}'")

        qs = urllib.parse.parse_qsl(parsed.query)
        for k, _ in qs:
            if k.startswith(FORBIDDEN_QUERY_PREFIXES) or k in FORBIDDEN_QUERY_KEYS:
                errors.append(f"{prefix}: forbidden tracking query param '{k}' in '{url}'")
        if "google_vignette" in parsed.fragment:
            errors.append(f"{prefix}: forbidden fragment in '{url}'")

        norm_url = f"{parsed.netloc.lower()}{parsed.path.rstrip('/')}"
        if parsed.query:
            norm_url += f"?{parsed.query}"
        if norm_url in seen_urls:
            errors.append(f"{prefix}: duplicate URL '{url}' (already used by '{seen_urls[norm_url]}')")
        else:
            seen_urls[norm_url] = item.get("name", "")

        if item.get("category") not in cat_ids:
            errors.append(f"{prefix}: unknown category '{item.get('category')}'")

        for tag in item.get("tags", []):
            if tag not in legend_keys:
                errors.append(f"{prefix}: unknown tag '{tag}'")

    return errors


def _group_items(data: dict) -> tuple[dict[str, list[dict]], list[dict]]:
    by_cat: dict[str, list[dict]] = defaultdict(list)
    for item in data["items"]:
        by_cat[item["category"]].append(item)
    for cat_items in by_cat.values():
        cat_items.sort(key=lambda x: x["name"].lower())
    active_cats = [c for c in data["categories"] if by_cat[c["id"]]]
    return by_cat, active_cats


def render_readme(data: dict) -> str:
    user = data["github_user"]
    repo = data["repo_name"]
    title = data["title"]
    tagline = data["tagline"]
    about = data["about"]
    legend = data["legend"]
    items = data["items"]
    sister_repos = data.get("sister_repos", [])

    emoji_by_key = {entry["key"]: entry["emoji"] for entry in legend}
    legend_order = [entry["key"] for entry in legend]
    by_cat, active_cats = _group_items(data)
    total_items = len(items)
    sample_cat = active_cats[0]["id"]
    sample_tag = legend[0]["key"]

    lines: list[str] = []
    lines.append("<!-- Improved compatibility of back to top link: See: https://github.com/othneildrew/Best-README-Template/pull/73 -->")
    lines.append('<a id="readme-top"></a>')
    lines.append("")
    lines.append("<!-- PROJECT SHIELDS -->")
    lines.append("[![Awesome][awesome-shield]][awesome-url]")
    lines.append("[![Contributors][contributors-shield]][contributors-url]")
    lines.append("[![Forks][forks-shield]][forks-url]")
    lines.append("[![Stargazers][stars-shield]][stars-url]")
    lines.append("[![Issues][issues-shield]][issues-url]")
    lines.append("[![CC0-1.0 License][license-shield]][license-url]")
    lines.append("")
    lines.append("<!-- PROJECT LOGO -->")
    lines.append("<br />")
    lines.append('<div align="center">')
    lines.append(f'  <a href="https://github.com/{user}/{repo}">')
    lines.append('    <img src="images/logo.svg" alt="Logo" width="88" height="88">')
    lines.append("  </a>")
    lines.append("")
    lines.append(f'  <h3 align="center">{title}</h3>')
    lines.append("")
    lines.append('  <p align="center">')
    lines.append(f"    {tagline}")
    lines.append("    <br />")
    lines.append(f"    <strong>{total_items} curated resources across {len(active_cats)} categories</strong>")
    lines.append("    <br />")
    lines.append(f'    <a href="https://github.com/{user}/{repo}/blob/main/docs/ARCHITECTURE.md"><strong>Explore the docs »</strong></a>')
    lines.append("    <br />")
    lines.append("    <br />")
    lines.append('    <a href="#resources">Browse Resources</a>')
    lines.append("    &middot;")
    lines.append(f'    <a href="https://github.com/{user}/{repo}/issues/new?labels=enhancement&template=submit-resource.md">Submit Resource</a>')
    lines.append("    &middot;")
    lines.append(f'    <a href="https://github.com/{user}/{repo}/issues/new?labels=bug&template=dead-link.md">Report Dead Link</a>')
    lines.append("  </p>")
    lines.append("</div>")
    lines.append("")
    lines.append("<!-- TABLE OF CONTENTS -->")
    lines.append("<details>")
    lines.append("  <summary>Table of Contents</summary>")
    lines.append("  <ol>")
    lines.append("    <li>")
    lines.append('      <a href="#about-the-project">About The Project</a>')
    lines.append("      <ul>")
    lines.append('        <li><a href="#why-this-collection">Why This Collection</a></li>')
    if sister_repos:
        lines.append('        <li><a href="#related-collections">Related Collections</a></li>')
    lines.append('        <li><a href="#built-with">Built With</a></li>')
    lines.append("      </ul>")
    lines.append("    </li>")
    lines.append('    <li><a href="#legend">Legend</a></li>')
    lines.append("    <li>")
    lines.append('      <a href="#resources">Resources</a>')
    lines.append("      <ul>")
    for cat in active_cats:
        lines.append(f'        <li><a href="#{cat["id"]}">{cat["emoji"]} {cat["title"]} ({len(by_cat[cat["id"]])})</a></li>')
    lines.append("      </ul>")
    lines.append("    </li>")
    lines.append("    <li>")
    lines.append('      <a href="#getting-started">Getting Started</a>')
    lines.append("      <ul>")
    lines.append('        <li><a href="#prerequisites">Prerequisites</a></li>')
    lines.append('        <li><a href="#installation">Installation</a></li>')
    lines.append("      </ul>")
    lines.append("    </li>")
    lines.append('    <li><a href="#usage">Usage</a></li>')
    lines.append('    <li><a href="#architecture">Architecture</a></li>')
    lines.append('    <li><a href="#roadmap">Roadmap</a></li>')
    lines.append('    <li><a href="#contributing">Contributing</a></li>')
    lines.append('    <li><a href="#license">License</a></li>')
    lines.append('    <li><a href="#contact">Contact</a></li>')
    lines.append('    <li><a href="#acknowledgments">Acknowledgments</a></li>')
    lines.append("  </ol>")
    lines.append("</details>")
    lines.append("")

    # ABOUT THE PROJECT
    lines.append("<!-- ABOUT THE PROJECT -->")
    lines.append("## About The Project")
    lines.append("")
    lines.append(about)
    lines.append("")
    lines.append("### Why This Collection")
    lines.append("")
    lines.append("- **Data-first & machine-readable:** Every resource is stored in [`data/resources.json`](data/resources.json) — ready for scripts, web directories, or MCP servers.")
    lines.append("- **Clean, deduplicated links:** Zero tracking query parameters (`utm_*`, `ref=`), zero duplicate URLs, and consistent inline stack badges.")
    lines.append("- **CI-verified maintenance:** Automated schema/README sync validation on every PR plus scheduled weekly link checks via `lychee`.")
    lines.append("")
    if sister_repos:
        lines.append("### Related Collections")
        lines.append("")
        for s_repo, s_desc in sister_repos:
            lines.append(f"- [**{s_repo}**](https://github.com/{user}/{s_repo}) — {s_desc}")
        lines.append("")
    lines.append("### Built With")
    lines.append("")
    lines.append("* [![JSON][json-shield]][json-url]")
    lines.append("* [![Python][python-shield]][python-url]")
    lines.append("* [![GitHub Actions][gha-shield]][gha-url]")
    lines.append("* [![Markdown][md-shield]][md-url]")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # LEGEND
    lines.append("<!-- LEGEND -->")
    lines.append("## Legend")
    lines.append("")
    lines.append("Inline badges communicate stack, capabilities, and scope at a glance:")
    lines.append("")
    lines.append("| Badge | Tag Key | Meaning |")
    lines.append("| :---: | :--- | :--- |")
    for entry in legend:
        lines.append(f"| {entry['emoji']} | `{entry['key']}` | {entry['label']} |")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # RESOURCES
    lines.append("<!-- RESOURCES -->")
    lines.append("## Resources")
    lines.append("")
    for cat in active_cats:
        cat_items = by_cat[cat["id"]]
        lines.append(f'<a id="{cat["id"]}"></a>')
        lines.append(f"### {cat['emoji']} {cat['title']}")
        lines.append("")
        if cat.get("description"):
            lines.append(f"_{cat['description']}_")
            lines.append("")
        for item in cat_items:
            item_tags = [t for t in legend_order if t in item.get("tags", [])]
            badge_str = " ".join(emoji_by_key[t] for t in item_tags)
            badges_part = f" {badge_str}" if badge_str else ""
            name = item["name"].replace("[", "\\[").replace("]", "\\]")
            desc = item["description"].strip()
            lines.append(f"- [**{name}**]({item['url']}){badges_part} — {desc}")
        lines.append("")
        lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
        lines.append("")

    # GETTING STARTED
    lines.append("<!-- GETTING STARTED -->")
    lines.append("## Getting Started")
    lines.append("")
    lines.append("Follow these steps to work with the collection locally, validate edits, or build downstream tools from `data/resources.json`.")
    lines.append("")
    lines.append("### Prerequisites")
    lines.append("")
    lines.append("- **Python 3.9+** (standard library only — zero third-party packages required)")
    lines.append("- **Git** (optional: `jq` for ad-hoc CLI filtering)")
    lines.append("")
    lines.append("### Installation")
    lines.append("")
    lines.append("1. Clone the repository:")
    lines.append("   ```sh")
    lines.append(f"   git clone https://github.com/{user}/{repo}.git")
    lines.append(f"   cd {repo}")
    lines.append("   ```")
    lines.append("2. Verify the dataset and generated documentation:")
    lines.append("   ```sh")
    lines.append("   python3 scripts/generate_readme.py --check")
    lines.append("   ```")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # USAGE
    lines.append("<!-- USAGE EXAMPLES -->")
    lines.append("## Usage")
    lines.append("")
    lines.append("### Regenerating Documentation")
    lines.append("")
    lines.append("After adding or updating entries in `data/resources.json`, run:")
    lines.append("")
    lines.append("```sh")
    lines.append("python3 scripts/generate_readme.py")
    lines.append("```")
    lines.append("")
    lines.append("This validates every URL, category, and tag, sorts entries alphabetically, and updates `README.md`, `docs/SCHEMA.md`, and `docs/ARCHITECTURE.md`.")
    lines.append("")
    lines.append("### Querying `data/resources.json`")
    lines.append("")
    lines.append("```sh")
    lines.append(f"# Filter entries in the '{sample_cat}' category with jq")
    lines.append(f"jq '.items[] | select(.category == \"{sample_cat}\") | {{name, url}}' data/resources.json")
    lines.append("")
    lines.append(f"# Find all entries tagged '{sample_tag}'")
    lines.append(f"jq '.items[] | select(.tags | index(\"{sample_tag}\")) | .name' data/resources.json")
    lines.append("```")
    lines.append("")
    lines.append("_For the complete schema specification and programmatic integration examples, see [docs/SCHEMA.md](docs/SCHEMA.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)._")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # ARCHITECTURE
    lines.append("<!-- ARCHITECTURE -->")
    lines.append("## Architecture")
    lines.append("")
    lines.append("```text")
    lines.append(f"{repo}/")
    lines.append("├── data/resources.json            # Single source of truth (metadata, legend, categories, items)")
    lines.append("├── scripts/generate_readme.py     # Zero-dependency validator + README/docs generator")
    lines.append("├── docs/")
    lines.append("│   ├── ARCHITECTURE.md            # System design, CI pipeline, programmatic consumption & troubleshooting")
    lines.append("│   └── SCHEMA.md                  # Full JSON schema, category IDs, tag reference & validation rules")
    lines.append("├── images/logo.svg                # Repository hero emblem")
    lines.append("├── .github/")
    lines.append("│   ├── ISSUE_TEMPLATE/            # Submit Resource & Dead Link issue templates")
    lines.append("│   ├── PULL_REQUEST_TEMPLATE.md   # Contributor PR checklist")
    lines.append("│   └── workflows/                 # PR validation (validate.yml) & weekly link checks (links.yml)")
    lines.append("├── CONTRIBUTING.md                # Contribution guidelines")
    lines.append("├── LICENSE                        # CC0 1.0 Universal")
    lines.append("└── README.md                      # Auto-generated curated directory")
    lines.append("```")
    lines.append("")
    lines.append("```text")
    lines.append("data/resources.json ──▶ scripts/generate_readme.py ──▶ README.md + docs/*.md ──▶ GitHub Actions CI")
    lines.append("```")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # ROADMAP
    lines.append("<!-- ROADMAP -->")
    lines.append("## Roadmap")
    lines.append("")
    lines.append("- [x] Structured JSON dataset (`data/resources.json`) with automated generator")
    lines.append("- [x] Automated PR schema/sync validation & weekly `lychee` dead-link checking")
    lines.append("- [x] Complete `docs/SCHEMA.md` and `docs/ARCHITECTURE.md` documentation")
    lines.append("- [ ] Searchable static web directory powered directly by `data/resources.json`")
    lines.append("- [ ] Lightweight MCP server exposing curated search to AI coding agents")
    lines.append("")
    lines.append(f"See the [open issues](https://github.com/{user}/{repo}/issues) for proposed additions and dead-link reports.")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # CONTRIBUTING
    lines.append("<!-- CONTRIBUTING -->")
    lines.append("## Contributing")
    lines.append("")
    lines.append("Contributions are what keep curated collections fresh and valuable. Any high-signal additions or dead-link fixes are **greatly appreciated** — please read [CONTRIBUTING.md](CONTRIBUTING.md) first.")
    lines.append("")
    lines.append("1. Fork the Project")
    lines.append("2. Create your Feature Branch (`git checkout -b add/resource-name`)")
    lines.append("3. Add your entry to `data/resources.json` and run `python3 scripts/generate_readme.py`")
    lines.append("4. Verify everything passes (`python3 scripts/generate_readme.py --check`)")
    lines.append("5. Commit your Changes (`git commit -m 'Add resource-name'`)")
    lines.append("6. Push to the Branch (`git push origin add/resource-name`)")
    lines.append("7. Open a Pull Request")
    lines.append("")
    lines.append("### Top contributors:")
    lines.append("")
    lines.append(f'<a href="https://github.com/{user}/{repo}/graphs/contributors">')
    lines.append(f'  <img src="https://contrib.rocks/image?repo={user}/{repo}" alt="contrib.rocks image" />')
    lines.append("</a>")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # LICENSE
    lines.append("<!-- LICENSE -->")
    lines.append("## License")
    lines.append("")
    lines.append("Distributed under the **CC0 1.0 Universal** license. See [`LICENSE`](LICENSE) for more information.")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # CONTACT
    lines.append("<!-- CONTACT -->")
    lines.append("## Contact")
    lines.append("")
    lines.append(f"Maintained by **[@{user}](https://github.com/{user})**")
    lines.append("")
    lines.append(f"Project Link: [https://github.com/{user}/{repo}](https://github.com/{user}/{repo})")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # ACKNOWLEDGMENTS
    lines.append("<!-- ACKNOWLEDGMENTS -->")
    lines.append("## Acknowledgments")
    lines.append("")
    lines.append("* Inspired by the visual legend & curation format of [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)")
    lines.append("* README layout powered by [othneildrew/Best-README-Template](https://github.com/othneildrew/Best-README-Template)")
    lines.append("* Link health checking powered by [lycheeverse/lychee](https://github.com/lycheeverse/lychee)")
    lines.append("* Badges provided by [Shields.io](https://shields.io) and [Awesome](https://awesome.re)")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # MARKDOWN REFERENCE LINKS
    lines.append("<!-- MARKDOWN LINKS & IMAGES -->")
    lines.append("<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->")
    lines.append("[awesome-shield]: https://awesome.re/badge-flat2.svg")
    lines.append("[awesome-url]: https://awesome.re")
    lines.append(f"[contributors-shield]: https://img.shields.io/github/contributors/{user}/{repo}.svg?style=for-the-badge")
    lines.append(f"[contributors-url]: https://github.com/{user}/{repo}/graphs/contributors")
    lines.append(f"[forks-shield]: https://img.shields.io/github/forks/{user}/{repo}.svg?style=for-the-badge")
    lines.append(f"[forks-url]: https://github.com/{user}/{repo}/network/members")
    lines.append(f"[stars-shield]: https://img.shields.io/github/stars/{user}/{repo}.svg?style=for-the-badge")
    lines.append(f"[stars-url]: https://github.com/{user}/{repo}/stargazers")
    lines.append(f"[issues-shield]: https://img.shields.io/github/issues/{user}/{repo}.svg?style=for-the-badge")
    lines.append(f"[issues-url]: https://github.com/{user}/{repo}/issues")
    lines.append(f"[license-shield]: https://img.shields.io/github/license/{user}/{repo}.svg?style=for-the-badge")
    lines.append(f"[license-url]: https://github.com/{user}/{repo}/blob/main/LICENSE")
    lines.append("[json-shield]: https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white")
    lines.append("[json-url]: https://www.json.org/")
    lines.append("[python-shield]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white")
    lines.append("[python-url]: https://www.python.org/")
    lines.append("[gha-shield]: https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white")
    lines.append("[gha-url]: https://github.com/features/actions")
    lines.append("[md-shield]: https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white")
    lines.append("[md-url]: https://www.markdownguide.org/")
    lines.append("")

    return "\n".join(lines)


def render_schema_doc(data: dict) -> str:
    title = data["title"]
    legend = data["legend"]
    by_cat, active_cats = _group_items(data)
    sample = data["items"][0]

    lines: list[str] = [
        f"# {title} — Data Schema",
        "",
        "This document specifies the structure and validation rules enforced on [`data/resources.json`](../data/resources.json) by [`scripts/generate_readme.py`](../scripts/generate_readme.py).",
        "",
        "## Top-Level Structure",
        "",
        "| Field | Type | Required | Description |",
        "| :--- | :--- | :---: | :--- |",
        "| `title` | `string` | Yes | Human-readable collection title rendered in the hero block. |",
        "| `repo_name` | `string` | Yes | GitHub repository slug. |",
        "| `github_user` | `string` | Yes | GitHub owner username used for shields and links. |",
        "| `tagline` | `string` | Yes | One-sentence summary of the collection. |",
        "| `about` | `string` | Yes | Markdown overview rendered under **About The Project**. |",
        "| `legend` | `LegendEntry[]` | Yes | Ordered list of inline tag definitions (`key`, `emoji`, `label`). |",
        "| `categories` | `Category[]` | Yes | Ordered list of category definitions (`id`, `title`, `emoji`, `description`). |",
        "| `items` | `ResourceItem[]` | Yes | All curated resources in this collection. |",
        "| `sister_repos` | `[string, string][]` | No | Related repositories shown under **Related Collections**. |",
        "",
        "## Resource Item Fields",
        "",
        "| Field | Type | Required | Rules |",
        "| :--- | :--- | :---: | :--- |",
        "| `name` | `string` | Yes | Concise display name (or `owner/repo` for GitHub repositories). |",
        "| `url` | `string` | Yes | Valid `http://` or `https://` URL, unique across the collection, no tracking params (`utm_*`, `srsltid`, etc.). |",
        "| `description` | `string` | Yes | Single-sentence factual description without promotional hype or invite links. |",
        "| `category` | `string` | Yes | Must match one of the `Category ID` values listed below. |",
        "| `tags` | `string[]` | No | Zero or more keys from the **Allowed Tags** table below. |",
        "",
        "### Example Entry",
        "",
        "```json",
        json.dumps(sample, indent=2, ensure_ascii=False),
        "```",
        "",
        "## Allowed Categories",
        "",
        "| Category ID | Emoji | Title | Current Count |",
        "| :--- | :---: | :--- | ---: |",
    ]
    for cat in active_cats:
        lines.append(f"| `{cat['id']}` | {cat['emoji']} | {cat['title']} | {len(by_cat[cat['id']])} |")

    lines.extend([
        "",
        "## Allowed Tags (`legend`)",
        "",
        "| Key | Badge | Meaning |",
        "| :--- | :---: | :--- |",
    ])
    for entry in legend:
        lines.append(f"| `{entry['key']}` | {entry['emoji']} | {entry['label']} |")

    lines.extend([
        "",
        "## Automated Validation Rules",
        "",
        "Running `python3 scripts/generate_readme.py --check` verifies:",
        "",
        "1. All required top-level and per-item fields are present and non-empty.",
        "2. Every `url` uses `http`/`https` with a valid host and zero forbidden tracking query parameters (`utm_*`, `srsltid`, `login-source`, etc.).",
        "3. No duplicate URLs exist (normalized by lowercase host, trimmed trailing slash, and query string).",
        "4. Every `category` exists in `categories` and every tag in `tags` exists in `legend`.",
        "5. `README.md`, `docs/SCHEMA.md`, and `docs/ARCHITECTURE.md` match the exact output generated from `data/resources.json`.",
        "",
    ])
    return "\n".join(lines)


def render_architecture_doc(data: dict) -> str:
    title = data["title"]
    repo = data["repo_name"]
    user = data["github_user"]
    total = len(data["items"])
    by_cat, active_cats = _group_items(data)
    sample_cat = active_cats[0]["id"]

    lines: list[str] = [
        f"# {title} — Architecture & Operations",
        "",
        f"This guide explains how **{title}** (`{total}` curated resources across `{len(active_cats)}` categories) is structured, generated, validated in CI, and consumed programmatically.",
        "",
        "## Design Principles",
        "",
        "1. **Single Source of Truth:** Contributors edit structured JSON (`data/resources.json`) rather than hand-formatting large Markdown tables or lists.",
        "2. **Zero Runtime Dependencies:** The generator (`scripts/generate_readme.py`) uses only the Python 3 standard library, so anyone can validate PRs locally in milliseconds.",
        "3. **Deterministic Output:** Entries are sorted alphabetically within each category and badges follow the canonical legend order, preventing merge conflicts and formatting drift.",
        "4. **Downstream Ready:** The JSON schema cleanly feeds static search websites, CLI utilities, or Model Context Protocol (MCP) servers.",
        "",
        "## Repository Layout",
        "",
        "```text",
        f"{repo}/",
        "├── data/",
        "│   └── resources.json                  # Canonical dataset (metadata + categories + items)",
        "├── scripts/",
        "│   └── generate_readme.py              # Validator and deterministic doc compiler",
        "├── docs/",
        "│   ├── ARCHITECTURE.md                 # This file (auto-generated)",
        "│   └── SCHEMA.md                       # JSON schema & allowed categories/tags (auto-generated)",
        "├── images/",
        "│   └── logo.svg                        # Repository hero emblem",
        "├── .github/",
        "│   ├── ISSUE_TEMPLATE/",
        "│   │   ├── dead-link.md                # Broken link report template",
        "│   │   └── submit-resource.md          # New resource suggestion template",
        "│   ├── PULL_REQUEST_TEMPLATE.md        # PR verification checklist",
        "│   └── workflows/",
        "│       ├── validate.yml                # Runs --check on every push & pull request",
        "│       └── links.yml                   # Weekly lychee dead-link audit",
        "├── CONTRIBUTING.md                     # Contributor workflow & quality bar",
        "├── LICENSE                             # CC0 1.0 Universal",
        "└── README.md                           # Compiled awesome list (auto-generated)",
        "```",
        "",
        "## Compilation & CI Pipeline",
        "",
        "```text",
        "  Edit data/resources.json",
        "             │",
        "             ▼",
        "  python3 scripts/generate_readme.py",
        "             │",
        "             ├──▶ Validates schema, tags, categories, duplicate & tracking URLs",
        "             ├──▶ Writes README.md (hero, shields, TOC, legend, sorted resources)",
        "             └──▶ Writes docs/SCHEMA.md & docs/ARCHITECTURE.md",
        "             │",
        "             ▼",
        "  GitHub Actions (.github/workflows/validate.yml)",
        "             └──▶ Runs `python3 scripts/generate_readme.py --check` on every push & PR",
        "",
        "  Weekly Cron (.github/workflows/links.yml)",
        "             └──▶ Runs `lychee` across README.md to surface stale or broken URLs",
        "```",
        "",
        "## Available Commands",
        "",
        "| Command | Purpose |",
        "| :--- | :--- |",
        "| `python3 scripts/generate_readme.py` | Validate `data/resources.json` and regenerate `README.md` + `docs/*.md`. |",
        "| `python3 scripts/generate_readme.py --check` | Exit with code `0` only if JSON is valid and all generated files match verbatim. |",
        "",
        "## Consuming the Dataset Programmatically",
        "",
        "You can fetch `data/resources.json` directly from GitHub Raw or clone the repo to power search UIs, scripts, or AI agents.",
        "",
        "### Python",
        "",
        "```python",
        "import json, urllib.request",
        "",
        f'URL = "https://raw.githubusercontent.com/{user}/{repo}/main/data/resources.json"',
        "data = json.loads(urllib.request.urlopen(URL).read())",
        f'matches = [item for item in data["items"] if item["category"] == "{sample_cat}"]',
        "for item in matches[:5]:",
        '    print(item["name"], "->", item["url"])',
        "```",
        "",
        "### JavaScript / TypeScript",
        "",
        "```ts",
        f'const res = await fetch("https://raw.githubusercontent.com/{user}/{repo}/main/data/resources.json");',
        "const data = await res.json();",
        "console.log(`Loaded ${data.items.length} curated resources`);",
        "```",
        "",
        "## Troubleshooting",
        "",
        "### `README.md is out of sync with data/resources.json`",
        "",
        "Run `python3 scripts/generate_readme.py` locally and commit the updated `README.md` and `docs/*.md` files alongside your `data/resources.json` edit.",
        "",
        "### `Validation failed: duplicate URL` or `forbidden tracking query param`",
        "",
        "- Remove any `utm_*`, `ref`, or `srsltid` parameters from the URL.",
        "- Search `data/resources.json` to confirm the tool is not already listed under a different category or casing.",
        "",
        "### `Validation failed: unknown category` or `unknown tag`",
        "",
        "Check [docs/SCHEMA.md](SCHEMA.md) for the exact list of supported category IDs and legend tag keys.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate resources.json and generate README.md + docs/")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if generated files are out of date")
    args = parser.parse_args()

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    errors = validate_data(data)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    targets = [
        (README_FILE, render_readme(data)),
        (SCHEMA_FILE, render_schema_doc(data)),
        (ARCH_FILE, render_architecture_doc(data)),
    ]

    if args.check:
        stale = []
        for path, expected in targets:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            print(
                f"Generated files out of sync with data/resources.json: {', '.join(stale)}. "
                "Run: python3 scripts/generate_readme.py",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {len(data['items'])} resources validated; README.md and docs/ are up to date.")
        return 0

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for path, content in targets:
        path.write_text(content, encoding="utf-8")
    print(
        f"Generated README.md + docs/SCHEMA.md + docs/ARCHITECTURE.md "
        f"({len(data['items'])} curated resources across {len(data['categories'])} categories)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
