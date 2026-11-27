#!/usr/bin/env python3
"""Validate data/resources.json and generate README.md.

Usage:
    python3 scripts/generate_readme.py          # Regenerate README.md
    python3 scripts/generate_readme.py --check  # Verify README.md is up to date (for CI)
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


def render_readme(data: dict) -> str:
    user = data["github_user"]
    repo = data["repo_name"]
    title = data["title"]
    tagline = data["tagline"]
    about = data["about"]
    legend = data["legend"]
    categories = data["categories"]
    items = data["items"]
    built_with = data.get("built_with", [])
    sister_repos = data.get("sister_repos", [])

    emoji_by_key = {entry["key"]: entry["emoji"] for entry in legend}
    legend_order = [entry["key"] for entry in legend]

    by_cat: dict[str, list[dict]] = defaultdict(list)
    for item in items:
        by_cat[item["category"]].append(item)
    for cat_items in by_cat.values():
        cat_items.sort(key=lambda x: x["name"].lower())

    total_items = len(items)
    active_cats = [c for c in categories if by_cat[c["id"]]]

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
    lines.append("<!-- PROJECT HERO -->")
    lines.append("<br />")
    lines.append('<div align="center">')
    lines.append(f'  <h1 align="center">{title}</h1>')
    lines.append('  <p align="center">')
    lines.append(f"    {tagline}")
    lines.append("    <br />")
    lines.append(f"    <strong>{total_items} curated resources across {len(active_cats)} categories</strong>")
    lines.append("    <br />")
    lines.append("    <br />")
    lines.append('    <a href="#resources"><strong>Browse Resources »</strong></a>')
    lines.append("    &middot;")
    lines.append(f'    <a href="https://github.com/{user}/{repo}/blob/main/CONTRIBUTING.md">Submit a Resource</a>')
    lines.append("    &middot;")
    lines.append(f'    <a href="https://github.com/{user}/{repo}/issues/new">Report Dead Link</a>')
    lines.append("  </p>")
    lines.append("</div>")
    lines.append("")
    lines.append("<!-- TABLE OF CONTENTS -->")
    lines.append("<details>")
    lines.append("  <summary>Table of Contents</summary>")
    lines.append("  <ol>")
    lines.append('    <li><a href="#about-the-project">About The Project</a></li>')
    lines.append('    <li><a href="#legend">Legend</a></li>')
    lines.append("    <li>")
    lines.append('      <a href="#resources">Resources</a>')
    lines.append("      <ul>")
    for cat in active_cats:
        anchor = cat["id"]
        lines.append(f'        <li><a href="#{anchor}">{cat["emoji"]} {cat["title"]} ({len(by_cat[cat["id"]])})</a></li>')
    lines.append("      </ul>")
    lines.append("    </li>")
    lines.append('    <li><a href="#getting-started">Getting Started</a></li>')
    lines.append('    <li><a href="#roadmap">Roadmap</a></li>')
    lines.append('    <li><a href="#contributing">Contributing</a></li>')
    lines.append('    <li><a href="#license">License</a></li>')
    lines.append('    <li><a href="#contact">Contact</a></li>')
    lines.append('    <li><a href="#acknowledgments">Acknowledgments</a></li>')
    lines.append("  </ol>")
    lines.append("</details>")
    lines.append("")
    lines.append("<!-- ABOUT THE PROJECT -->")
    lines.append("## About The Project")
    lines.append("")
    lines.append(about)
    lines.append("")
    if sister_repos:
        lines.append("### Related Collections")
        lines.append("")
        for s_repo, s_desc in sister_repos:
            lines.append(f"- [**{s_repo}**](https://github.com/{user}/{s_repo}) — {s_desc}")
        lines.append("")
    if built_with:
        lines.append("### Built With")
        lines.append("")
        for b_name, b_badge, b_url in built_with:
            lines.append(f"* [![{b_name}]({b_badge})]({b_url})")
        lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # LEGEND
    lines.append("<!-- LEGEND -->")
    lines.append("## Legend")
    lines.append("")
    lines.append("Inline badges indicate stack, scope, and format at a glance:")
    lines.append("")
    lines.append("| Badge | Meaning |")
    lines.append("| :---: | :--- |")
    for entry in legend:
        lines.append(f"| {entry['emoji']} | {entry['label']} |")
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
    lines.append("`README.md` is generated directly from [`data/resources.json`](data/resources.json). To add or update entries locally:")
    lines.append("")
    lines.append("### Prerequisites")
    lines.append("")
    lines.append("- Python 3.9+ (standard library only, no external dependencies)")
    lines.append("")
    lines.append("### Usage")
    lines.append("")
    lines.append("1. Clone the repository:")
    lines.append("   ```sh")
    lines.append(f"   git clone https://github.com/{user}/{repo}.git")
    lines.append(f"   cd {repo}")
    lines.append("   ```")
    lines.append("2. Add or edit entries in `data/resources.json`.")
    lines.append("3. Validate and regenerate `README.md`:")
    lines.append("   ```sh")
    lines.append("   python3 scripts/generate_readme.py")
    lines.append("   ```")
    lines.append("4. Verify everything is in sync before opening a PR:")
    lines.append("   ```sh")
    lines.append("   python3 scripts/generate_readme.py --check")
    lines.append("   ```")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # ROADMAP
    lines.append("<!-- ROADMAP -->")
    lines.append("## Roadmap")
    lines.append("")
    lines.append("- [x] Structured JSON source of truth (`data/resources.json`) with automated `README.md` generator")
    lines.append("- [x] Automated schema validation & weekly dead-link checker via GitHub Actions")
    lines.append("- [ ] Searchable web directory powered directly by `data/resources.json`")
    lines.append("- [ ] MCP server interface for querying curated resources from coding agents")
    lines.append("")
    lines.append(f"See the [open issues](https://github.com/{user}/{repo}/issues) for proposed additions and link reports.")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # CONTRIBUTING
    lines.append("<!-- CONTRIBUTING -->")
    lines.append("## Contributing")
    lines.append("")
    lines.append("Contributions make awesome lists stay fresh and genuinely useful! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a PR.")
    lines.append("")
    lines.append("1. Fork the repository")
    lines.append("2. Create your branch (`git checkout -b add/resource-name`)")
    lines.append("3. Add your resource to `data/resources.json` and run `python3 scripts/generate_readme.py`")
    lines.append("4. Commit your changes (`git commit -m 'Add resource-name'`)")
    lines.append("5. Push to the branch (`git push origin add/resource-name`) and open a Pull Request")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # LICENSE
    lines.append("<!-- LICENSE -->")
    lines.append("## License")
    lines.append("")
    lines.append("Distributed under the CC0 1.0 Universal license. See [`LICENSE`](LICENSE) for more information.")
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
    lines.append("* Inspired by the curation format of [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)")
    lines.append("* README layout adapted from [othneildrew/Best-README-Template](https://github.com/othneildrew/Best-README-Template)")
    lines.append("* All open-source authors and maintainers building the tools listed above")
    lines.append("")
    lines.append('<p align="right">(<a href="#readme-top">back to top</a>)</p>')
    lines.append("")

    # MARKDOWN REFERENCE LINKS
    lines.append("<!-- MARKDOWN LINKS & IMAGES -->")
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
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate resources.json and generate README.md")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of date")
    args = parser.parse_args()

    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    errors = validate_data(data)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    rendered = render_readme(data)
    if args.check:
        if not README_FILE.exists():
            print("README.md does not exist. Run: python3 scripts/generate_readme.py", file=sys.stderr)
            return 1
        current = README_FILE.read_text(encoding="utf-8")
        if current != rendered:
            print("README.md is out of sync with data/resources.json. Run: python3 scripts/generate_readme.py", file=sys.stderr)
            return 1
        print(f"OK: {len(data['items'])} resources validated and README.md is up to date.")
        return 0

    README_FILE.write_text(rendered, encoding="utf-8")
    print(f"Generated {README_FILE} with {len(data['items'])} curated resources across {len(data['categories'])} categories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
