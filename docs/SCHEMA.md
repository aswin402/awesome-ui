# Awesome UI — Data Schema

This document specifies the structure and validation rules enforced on [`data/resources.json`](../data/resources.json) by [`scripts/generate_readme.py`](../scripts/generate_readme.py).

## Top-Level Structure

| Field | Type | Required | Description |
| :--- | :--- | :---: | :--- |
| `title` | `string` | Yes | Human-readable collection title rendered in the hero block. |
| `repo_name` | `string` | Yes | GitHub repository slug. |
| `github_user` | `string` | Yes | GitHub owner username used for shields and links. |
| `tagline` | `string` | Yes | One-sentence summary of the collection. |
| `about` | `string` | Yes | Markdown overview rendered under **About The Project**. |
| `legend` | `LegendEntry[]` | Yes | Ordered list of inline tag definitions (`key`, `emoji`, `label`). |
| `categories` | `Category[]` | Yes | Ordered list of category definitions (`id`, `title`, `emoji`, `description`). |
| `items` | `ResourceItem[]` | Yes | All curated resources in this collection. |
| `sister_repos` | `[string, string][]` | No | Related repositories shown under **Related Collections**. |

## Resource Item Fields

| Field | Type | Required | Rules |
| :--- | :--- | :---: | :--- |
| `name` | `string` | Yes | Concise display name (or `owner/repo` for GitHub repositories). |
| `url` | `string` | Yes | Valid `http://` or `https://` URL, unique across the collection, no tracking params (`utm_*`, `srsltid`, etc.). |
| `description` | `string` | Yes | Single-sentence factual description without promotional hype or invite links. |
| `category` | `string` | Yes | Must match one of the `Category ID` values listed below. |
| `tags` | `string[]` | No | Zero or more keys from the **Allowed Tags** table below. |

### Example Entry

```json
{
  "name": "21st.dev",
  "url": "https://21st.dev/community/components",
  "description": "Community marketplace and registry of polished React + shadcn/ui components.",
  "category": "shadcn-react",
  "tags": [
    "react",
    "shadcn"
  ]
}
```

## Allowed Categories

| Category ID | Emoji | Title | Current Count |
| :--- | :---: | :--- | ---: |
| `shadcn-react` | ✨ | Shadcn & React UI Libraries | 63 |
| `ai-agent-ui` | 🤖 | AI & Agent UI Kits | 24 |
| `animations-motion` | 🎞️ | Animations & Micro-Interactions | 44 |
| `css-effects-loaders` | 🎨 | CSS Effects, Loaders & Toggles | 18 |
| `3d-webgl-shaders` | 🧊 | 3D, WebGL & Shaders | 16 |
| `flutter-ui` | 📱 | Flutter UI & Packages | 13 |
| `icons-svgs` | 💠 | Icons & SVG Libraries | 14 |
| `colors-gradients-fonts` | 🌈 | Colors, Gradients & Fonts | 13 |
| `design-inspiration` | 👀 | Design Inspiration & Galleries | 16 |
| `design-tools-diagrams` | 🛠️ | Design Tools, Kits & Diagrams | 23 |
| `ui-design-skills` | 🧩 | UI & Design Agent Skills | 42 |

## Allowed Tags (`legend`)

| Key | Badge | Meaning |
| :--- | :---: | :--- |
| `react` | ⚛️ | React / Next.js |
| `shadcn` | ✨ | shadcn/ui ecosystem |
| `tailwind` | 🎨 | Tailwind / CSS |
| `animated` | 🎞️ | Animations & micro-interactions |
| `ai` | 🤖 | AI-native / Agent UI |
| `3d` | 🧊 | 3D / WebGL / Shaders |
| `flutter` | 📱 | Flutter / Dart |
| `skill` | 🧩 | AI coding agent skill |
| `oss` | 📦 | Open source repository |

## Automated Validation Rules

Running `python3 scripts/generate_readme.py --check` verifies:

1. All required top-level and per-item fields are present and non-empty.
2. Every `url` uses `http`/`https` with a valid host and zero forbidden tracking query parameters (`utm_*`, `srsltid`, `login-source`, etc.).
3. No duplicate URLs exist (normalized by lowercase host, trimmed trailing slash, and query string).
4. Every `category` exists in `categories` and every tag in `tags` exists in `legend`.
5. `README.md`, `docs/SCHEMA.md`, and `docs/ARCHITECTURE.md` match the exact output generated from `data/resources.json`.
