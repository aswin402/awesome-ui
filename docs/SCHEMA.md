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
  "category": "shadcn-ui-blocks",
  "tags": [
    "react",
    "shadcn"
  ]
}
```

## Allowed Categories

| Category ID | Emoji | Title | Current Count |
| :--- | :---: | :--- | ---: |
| `shadcn-ui-blocks` | ✨ | Shadcn/UI Registries & Blocks | 22 |
| `react-tailwind-ui` | ⚛️ | React, Tailwind & Component Libraries | 40 |
| `specialized-ui` | 🎛️ | Charts, Audio & Gamification UI | 4 |
| `ai-agent-ui-kits` | 🤖 | AI Chat & Agent UI Kits | 16 |
| `ai-design-prompts` | 🪄 | AI Design Workspaces & Prompts | 9 |
| `animation-engines` | ⚡ | Animation Engines & Motion Libraries | 14 |
| `animated-react-components` | 🎞️ | Animated React & Micro-Interaction Kits | 23 |
| `cursors-scroll-css` | 🖱️ | Cursors, Loaders, Toggles & CSS Effects | 22 |
| `3d-webgl-shaders` | 🧊 | 3D, WebGL & Shaders | 10 |
| `canvas-physics-creative` | 🎮 | 2D Canvas, Physics & Creative Coding | 6 |
| `flutter-ui` | 📱 | Flutter UI & Packages | 13 |
| `icons-svgs` | 💠 | Icons & SVG Libraries | 15 |
| `colors-gradients-typography` | 🌈 | Colors, Gradients & Typography | 12 |
| `design-inspiration` | 👀 | Design Inspiration & Galleries | 16 |
| `design-tools-kits` | 🛠️ | Prototyping, UI Kits & Image Tools | 19 |
| `diagram-tools` | 📐 | Diagrams & Visual Documentation | 4 |
| `skills-frontend-ui` | 🧩 | Skills: Frontend, React & Design Systems | 21 |
| `skills-gsap-motion` | 🌀 | Skills: GSAP, Scroll & Motion | 13 |
| `skills-3d-diagrams` | 🗺️ | Skills: 3D Web & Diagrams | 8 |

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
