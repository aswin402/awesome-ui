# Awesome UI — Architecture & Operations

This guide explains how **Awesome UI** (`287` curated resources across `19` categories) is structured, generated, validated in CI, and consumed programmatically.

## Design Principles

1. **Single Source of Truth:** Contributors edit structured JSON (`data/resources.json`) rather than hand-formatting large Markdown tables or lists.
2. **Zero Runtime Dependencies:** The generator (`scripts/generate_readme.py`) uses only the Python 3 standard library, so anyone can validate PRs locally in milliseconds.
3. **Deterministic Output:** Entries are sorted alphabetically within each category and badges follow the canonical legend order, preventing merge conflicts and formatting drift.
4. **Downstream Ready:** The JSON schema cleanly feeds static search websites, CLI utilities, or Model Context Protocol (MCP) servers.

## Repository Layout

```text
awesome-ui/
├── data/
│   └── resources.json                  # Canonical dataset (metadata + categories + items)
├── scripts/
│   └── generate_readme.py              # Validator and deterministic doc compiler
├── docs/
│   ├── ARCHITECTURE.md                 # This file (auto-generated)
│   └── SCHEMA.md                       # JSON schema & allowed categories/tags (auto-generated)
├── images/
│   └── logo.svg                        # Repository hero emblem
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── dead-link.md                # Broken link report template
│   │   └── submit-resource.md          # New resource suggestion template
│   ├── PULL_REQUEST_TEMPLATE.md        # PR verification checklist
│   └── workflows/
│       ├── validate.yml                # Runs --check on every push & pull request
│       └── links.yml                   # Weekly lychee dead-link audit
├── CONTRIBUTING.md                     # Contributor workflow & quality bar
├── LICENSE                             # CC0 1.0 Universal
└── README.md                           # Compiled awesome list (auto-generated)
```

## Compilation & CI Pipeline

```text
  Edit data/resources.json
             │
             ▼
  python3 scripts/generate_readme.py
             │
             ├──▶ Validates schema, tags, categories, duplicate & tracking URLs
             ├──▶ Writes README.md (hero, shields, TOC, legend, sorted resources)
             └──▶ Writes docs/SCHEMA.md & docs/ARCHITECTURE.md
             │
             ▼
  GitHub Actions (.github/workflows/validate.yml)
             └──▶ Runs `python3 scripts/generate_readme.py --check` on every push & PR

  Weekly Cron (.github/workflows/links.yml)
             └──▶ Runs `lychee` across README.md to surface stale or broken URLs
```

## Available Commands

| Command | Purpose |
| :--- | :--- |
| `python3 scripts/generate_readme.py` | Validate `data/resources.json` and regenerate `README.md` + `docs/*.md`. |
| `python3 scripts/generate_readme.py --check` | Exit with code `0` only if JSON is valid and all generated files match verbatim. |

## Consuming the Dataset Programmatically

You can fetch `data/resources.json` directly from GitHub Raw or clone the repo to power search UIs, scripts, or AI agents.

### Python

```python
import json, urllib.request

URL = "https://raw.githubusercontent.com/aswin402/awesome-ui/main/data/resources.json"
data = json.loads(urllib.request.urlopen(URL).read())
matches = [item for item in data["items"] if item["category"] == "shadcn-ui-blocks"]
for item in matches[:5]:
    print(item["name"], "->", item["url"])
```

### JavaScript / TypeScript

```ts
const res = await fetch("https://raw.githubusercontent.com/aswin402/awesome-ui/main/data/resources.json");
const data = await res.json();
console.log(`Loaded ${data.items.length} curated resources`);
```

## Troubleshooting

### `README.md is out of sync with data/resources.json`

Run `python3 scripts/generate_readme.py` locally and commit the updated `README.md` and `docs/*.md` files alongside your `data/resources.json` edit.

### `Validation failed: duplicate URL` or `forbidden tracking query param`

- Remove any `utm_*`, `ref`, or `srsltid` parameters from the URL.
- Search `data/resources.json` to confirm the tool is not already listed under a different category or casing.

### `Validation failed: unknown category` or `unknown tag`

Check [docs/SCHEMA.md](SCHEMA.md) for the exact list of supported category IDs and legend tag keys.
