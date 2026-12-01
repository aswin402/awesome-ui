<!-- Improved compatibility of back to top link: See: https://github.com/othneildrew/Best-README-Template/pull/73 -->
<a id="readme-top"></a>

<!-- PROJECT SHIELDS -->
[![Awesome][awesome-shield]][awesome-url]
[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![CC0-1.0 License][license-shield]][license-url]

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/aswin402/awesome-ui">
    <img src="images/logo.svg" alt="Logo" width="88" height="88">
  </a>

  <h3 align="center">Awesome UI</h3>

  <p align="center">
    A curated, opinionated collection of modern React, Tailwind, shadcn/ui, AI-native UI, animation, 3D, Flutter, and design-engineering resources.
    <br />
    <strong>287 curated resources across 19 categories</strong>
    <br />
    <a href="https://github.com/aswin402/awesome-ui/blob/main/docs/ARCHITECTURE.md"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="#resources">Browse Resources</a>
    &middot;
    <a href="https://github.com/aswin402/awesome-ui/issues/new?labels=enhancement&template=submit-resource.md">Submit Resource</a>
    &middot;
    <a href="https://github.com/aswin402/awesome-ui/issues/new?labels=bug&template=dead-link.md">Report Dead Link</a>
  </p>
</div>

<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#why-this-collection">Why This Collection</a></li>
        <li><a href="#related-collections">Related Collections</a></li>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li><a href="#legend">Legend</a></li>
    <li>
      <a href="#resources">Resources</a>
      <ul>
        <li><a href="#shadcn-ui-blocks">✨ Shadcn/UI Registries & Blocks (22)</a></li>
        <li><a href="#react-tailwind-ui">⚛️ React, Tailwind & Component Libraries (40)</a></li>
        <li><a href="#specialized-ui">🎛️ Charts, Audio & Gamification UI (4)</a></li>
        <li><a href="#ai-agent-ui-kits">🤖 AI Chat & Agent UI Kits (16)</a></li>
        <li><a href="#ai-design-prompts">🪄 AI Design Workspaces & Prompts (9)</a></li>
        <li><a href="#animation-engines">⚡ Animation Engines & Motion Libraries (14)</a></li>
        <li><a href="#animated-react-components">🎞️ Animated React & Micro-Interaction Kits (23)</a></li>
        <li><a href="#cursors-scroll-css">🖱️ Cursors, Loaders, Toggles & CSS Effects (22)</a></li>
        <li><a href="#3d-webgl-shaders">🧊 3D, WebGL & Shaders (10)</a></li>
        <li><a href="#canvas-physics-creative">🎮 2D Canvas, Physics & Creative Coding (6)</a></li>
        <li><a href="#flutter-ui">📱 Flutter UI & Packages (13)</a></li>
        <li><a href="#icons-svgs">💠 Icons & SVG Libraries (15)</a></li>
        <li><a href="#colors-gradients-typography">🌈 Colors, Gradients & Typography (12)</a></li>
        <li><a href="#design-inspiration">👀 Design Inspiration & Galleries (16)</a></li>
        <li><a href="#design-tools-kits">🛠️ Prototyping, UI Kits & Image Tools (19)</a></li>
        <li><a href="#diagram-tools">📐 Diagrams & Visual Documentation (4)</a></li>
        <li><a href="#skills-frontend-ui">🧩 Skills: Frontend, React & Design Systems (21)</a></li>
        <li><a href="#skills-gsap-motion">🌀 Skills: GSAP, Scroll & Motion (13)</a></li>
        <li><a href="#skills-3d-diagrams">🗺️ Skills: 3D Web & Diagrams (8)</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#architecture">Architecture</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

<!-- ABOUT THE PROJECT -->
## About The Project

**Awesome UI** brings together 250+ high-craft frontend UI component libraries, AI-agent interface kits, micro-interaction and motion primitives, WebGL/3D tools, icon/color systems, and design-engineering skills in one structured, machine-readable repository.

Every entry is stored in [`data/resources.json`](data/resources.json) and compiled into this `README.md` using a zero-dependency generator script, keeping categories alphabetical, links clean, and metadata ready for search portals or MCP integrations.

### Why This Collection

- **Data-first & machine-readable:** Every resource is stored in [`data/resources.json`](data/resources.json) — ready for scripts, web directories, or MCP servers.
- **Clean, deduplicated links:** Zero tracking query parameters (`utm_*`, `ref=`), zero duplicate URLs, and consistent inline stack badges.
- **CI-verified maintenance:** Automated schema/README sync validation on every PR plus scheduled weekly link checks via `lychee`.

### Related Collections

- [**awesome-agent-stack**](https://github.com/aswin402/awesome-agent-stack) — AI coding agents, MCP servers, skills, memory, code graphs, and local LLM infra.
- [**awesome-code-video**](https://github.com/aswin402/awesome-code-video) — Programmatic video engines, motion skills, AI video/image generation, voice, and avatars.

### Built With

* [![JSON][json-shield]][json-url]
* [![Python][python-shield]][python-url]
* [![GitHub Actions][gha-shield]][gha-url]
* [![Markdown][md-shield]][md-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LEGEND -->
## Legend

Inline badges communicate stack, capabilities, and scope at a glance:

| Badge | Tag Key | Meaning |
| :---: | :--- | :--- |
| ⚛️ | `react` | React / Next.js |
| ✨ | `shadcn` | shadcn/ui ecosystem |
| 🎨 | `tailwind` | Tailwind / CSS |
| 🎞️ | `animated` | Animations & micro-interactions |
| 🤖 | `ai` | AI-native / Agent UI |
| 🧊 | `3d` | 3D / WebGL / Shaders |
| 📱 | `flutter` | Flutter / Dart |
| 🧩 | `skill` | AI coding agent skill |
| 📦 | `oss` | Open source repository |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- RESOURCES -->
## Resources

<a id="shadcn-ui-blocks"></a>
### ✨ Shadcn/UI Registries & Blocks

_shadcn/ui registries, drop-in blocks, dashboards, expansions, and terminal components._

- [**21st.dev**](https://21st.dev/community/components) ⚛️ ✨ — Community marketplace and registry of polished React + shadcn/ui components.
- [**Arc UI**](https://uiarc.dev/components/button) ⚛️ ✨ 🎞️ — Free animated React and shadcn/ui components.
- [**birobirobiro/awesome-shadcn-ui**](https://github.com/birobirobiro/awesome-shadcn-ui) ⚛️ ✨ 📦 — A curated list of awesome things related to shadcn/ui.
- [**blocks.so**](https://blocks.so/) ⚛️ ✨ — 60+ free, clean shadcn/ui application and layout blocks for React.
- [**Efferd**](https://efferd.com/blocks) ⚛️ ✨ 🎨 — Polished marketing and SaaS shadcn/ui blocks built with Tailwind CSS.
- [**Kibo UI**](https://www.kibo-ui.com/components/color-picker) ⚛️ ✨ — Composable, production-grade shadcn/ui components for React apps.
- [**Kobra Systems**](https://kobra.systems/components/input-otp) ⚛️ ✨ — Specialized shadcn/ui form and input components for React.
- [**Kokonut UI**](https://kokonutui.com/docs/ai/ai-prompt) ⚛️ ✨ 🎞️ 🤖 — Copy-paste animated React & shadcn/ui components including AI inputs.
- [**Launch UI**](https://www.launchuicomponents.com/docs/components/badge) ⚛️ ✨ 🎨 — Landing page components and blocks built with React, shadcn/ui, and Tailwind.
- [**MVPBlocks**](https://blocks.mvp-subha.me/docs/pages/waitlist) ⚛️ ✨ — Open-source shadcn/ui landing pages, waitlists, and SaaS UI blocks.
- [**ReUI**](https://reui.io/components) ⚛️ ✨ 🎨 — Open-source React and Tailwind component library built for shadcn/ui.
- [**Shadcn Studio**](https://shadcnstudio.com/blocks) ⚛️ ✨ — Free and pro shadcn/ui blocks, dashboards, and themed component variants.
- [**Shadcn UI Blocks**](https://www.shadcnui-blocks.com/blocks) ⚛️ ✨ — Copy-paste shadcn/ui sections, tables, navbars, and marketing blocks.
- [**shadcn-labs/termcn**](https://github.com/shadcn-labs/termcn) ⚛️ ✨ 📦 — Beautiful terminal UI components, built on Ink and OpenTUI. 100% Free, Zero config, one command setup.
- [**shadcn.io**](https://www.shadcn.io/background/fireflies) ⚛️ ✨ 🎞️ — Community shadcn/ui animated backgrounds, effects, and component blocks.
- [**shadcn/ui**](https://ui.shadcn.com/) ⚛️ ✨ 🎨 — Accessible, copy-paste React components built on Radix/Base UI and Tailwind.
- [**shadcn/ui Expansions**](https://shadcnui-expansions.typeart.cc/docs/spinner) ⚛️ ✨ — Community-built extra components extending shadcn/ui (spinners, selectors, etc.).
- [**ShadcnSpace**](https://shadcnspace.com/) ⚛️ ✨ — Free and pro shadcn/ui blocks, dashboards, and landing templates.
- [**Spectrum UI**](https://ui.spectrumhq.in/docs/avatar-stack) ⚛️ ✨ — Open-source React and shadcn/ui components for modern web apps.
- [**StackZero UI**](https://ui.stackzero.co/docs/blocks/product-variants) ⚛️ ✨ — E-commerce and SaaS React UI blocks designed for shadcn/ui.
- [**Tailark**](https://tailark.com/blocks/quartz) ⚛️ ✨ 🎨 — Modern Tailwind CSS and shadcn/ui marketing and SaaS blocks.
- [**uibrik**](https://uibrik.com/components/download-button) ⚛️ ✨ 🎞️ — Stateful shadcn/ui animated buttons and micro-interaction components.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="react-tailwind-ui"></a>
### ⚛️ React, Tailwind & Component Libraries

_Full component libraries, design systems, and multi-framework UI kits for React, Tailwind, Angular, and Svelte._

- [**8StarLabs UI**](https://ui.8starlabs.com/) ⚛️ — Modern React component library and design primitives.
- [**Aceternity UI**](https://ui.aceternity.com/) ⚛️ 🎨 🎞️ — Animated React & Tailwind CSS component library built with Framer Motion.
- [**affectUI**](https://www.affectui.com/components) ⚛️ — Modern React UI components focused on clean visual polish.
- [**Astryx UI**](https://astryx.atmeta.com/components) ⚛️ — Modern React component library for dashboards and web interfaces.
- [**bigbullui**](https://ui.bigbullapp.com/docs/design) ⚛️ — Design system, tokens, icons, and React UI components.
- [**BoardUI**](https://www.boardui.com/components) ⚛️ 🎨 — React & Tailwind dashboard components, data tables, and filters.
- [**Build UI Recipes**](https://buildui.com/recipes) ⚛️ 🎨 🎞️ — Interactive React, Tailwind, and Framer Motion UI engineering recipes.
- [**Componentry**](https://componentry.dev/docs) ⚛️ — Theme-first React UI component library with utility styling props.
- [**coss ui**](https://coss.com/ui) ⚛️ — Polished accessible React UI primitives and scroll/particle components.
- [**CUE Design**](https://www.cuedesign.space/) — Awwwards-inspired interactive UI components for creative web builders.
- [**daisyUI**](https://daisyui.com/) 🎨 — Popular semantic component plugin and theme system for Tailwind CSS.
- [**Dissolve**](https://dissolve.rselmi.com/components/) ⚛️ 🎞️ — Cross-platform animated UI components for React and React Native.
- [**EasyFrontend**](https://easyfrontend.com/bootstrap) ⚛️ 🎨 — Ready-to-use Bootstrap, React, and Tailwind HTML UI component blocks.
- [**Flowbite React**](https://flowbite-react.com/) ⚛️ 🎨 — Open-source React component library built on top of Tailwind CSS.
- [**Gelatin UI**](https://gelatinui.com/components/button-group) ⚛️ 🎨 — Playful, tactile React & Tailwind UI components.
- [**Great UI**](https://www.great-ui.com/components) ⚛️ 🎨 — Copy-paste Tailwind and React UI component library.
- [**HeroUI**](https://heroui.com/en/docs/react/components) ⚛️ 🎨 — Accessible, fast React UI component library powered by Tailwind CSS.
- [**Landingfolio**](https://www.landingfolio.com/components) ⚛️ 🎨 — Gallery of 4,600+ landing page inspirations and Tailwind/React UI components.
- [**Magic UI**](https://magicui.design/docs/components/marquee) ⚛️ 🎨 🎞️ — Animated React components and templates built with Tailwind CSS and Motion.
- [**Material Design 3**](https://m3.material.io/) — Google's official open-source design system, tokens, and component specs.
- [**Material Tailwind**](https://www.material-tailwind.com/docs/react/navbar) ⚛️ 🎨 — React and HTML UI components blending Material Design with Tailwind CSS.
- [**MDBootstrap React**](https://mdbootstrap.com/docs/react/components/buttons/) ⚛️ — Material Design for Bootstrap UI kit and component suite for React.
- [**Nyx UI**](https://nyxui.com/components/music-player) ⚛️ 🎨 🎞️ — Modern animated React & Next.js UI components built on Tailwind CSS.
- [**Origin UI (Angular)**](https://www.originui-ng.com/) ⚛️ 🎨 — Tailwind CSS UI components ported for Angular and RadixNG.
- [**Pin UI**](https://www.pinui.xyz/components) ⚛️ — Clean copy-paste React UI component collection.
- [**Pioneer UI**](https://www.pioneerui.com/docs/components/glow-card) ⚛️ 🎨 🎞️ — Modern animated React UI components and glow effects for Tailwind CSS.
- [**Preline UI**](https://preline.co/docs/components/searchbox.html) 🎨 — Open-source Tailwind CSS UI components, command palettes, and templates.
- [**Rare UI**](https://www.rareui.com/components) ⚛️ 🎨 🎞️ — Animated React & Tailwind UI component collection.
- [**React Bootstrap**](https://react-bootstrap.netlify.app/docs/components/navbar/) ⚛️ — Bootstrap components rebuilt from scratch as native React components.
- [**ReactComponents**](https://www.reactcomponents.com/) ⚛️ — Searchable registry and showcase of community React UI components.
- [**Ruixen UI**](https://ruixen.com/docs/components) ⚛️ 🎨 — Copy-paste modern React and Tailwind CSS component blocks.
- [**Skiper UI**](https://skiper-ui.com/components) ⚛️ 🎞️ — Uncommon animated React components and micro-interactions for modern sites.
- [**SmoothUI**](https://smoothui.dev/docs/components) ⚛️ 🎨 🎞️ 🤖 — Fluid animated React & Tailwind components including AI UI elements.
- [**Space UI**](https://www.spaceui.one/components) ⚛️ 🎨 🎞️ — Animated visual components and interactive orbs for React & Tailwind.
- [**Svelte Bits**](https://sveltebits.xyz/) 🎞️ — Animated UI components and micro-interactions built natively for Svelte.
- [**The Component Gallery**](https://component.gallery/) — Reference index of UI components across real-world design systems.
- [**TheMicro**](https://the-micro.vercel.app/) ⚛️ 🎨 — Minimalist micro-component showcase for React and Tailwind.
- [**UI-Layouts**](https://www.ui-layouts.com/components) ⚛️ 🎨 🎞️ 🧊 — Open-source animated React, Tailwind, and R3F layout components.
- [**Vengeance UI**](https://www.vengenceui.com/components/expandable-bento-grid) ⚛️ 🎨 🎞️ — Animated React & Tailwind UI components (bento grids, books, reveals).
- [**Watermelon UI**](https://ui.watermelon.sh/home) ⚛️ — React dashboard blocks, charts, and interactive UI components.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="specialized-ui"></a>
### 🎛️ Charts, Audio & Gamification UI

_Domain-specific React UI components for charts, audio players, and leaderboards._

- [**audio/ui**](https://www.audio-ui.dev/docs/components) ⚛️ — Specialized React UI components for audio players, waveforms, and media.
- [**Evil Charts**](https://evilcharts.com/) ⚛️ ✨ 🎞️ — Beautiful, animated React chart components built for shadcn/ui.
- [**Questera AI UI SDK**](https://docs.questera.ai/) ⚛️ 🤖 — Gamification and leaderboard UI components for React and React Native.
- [**Trophy UI**](https://ui.trophy.so/docs/components/leaderboard-podium) ⚛️ — Gamification UI components (leaderboards, streaks, badges) for React.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="ai-agent-ui-kits"></a>
### 🤖 AI Chat & Agent UI Kits

_Generative UI frameworks, chat primitives, chain-of-thought displays, and MCP App blocks._

- [**a2ui-project/a2ui**](https://github.com/a2ui-project/a2ui) ⚛️ 🤖 📱 📦 — Open-source generative UI framework: agents stream layout data, and apps render it with native components in React, Angular, Lit, Flutter, SwiftUI and Jetpack Compose.
- [**Agentic UI (agenticui.dev)**](https://agenticui.dev/primitives/checkbox) 🤖 — Accessible UI primitives built specifically for agentic web interfaces.
- [**Agentic UI (agenticui.in)**](https://agenticui.in/prompts/components) ⚛️ 🎞️ 🤖 — 360+ animated React UI components and prompts tailored for AI agents.
- [**AI SDK Agents Components**](https://www.aisdkagents.com/ai-components) ⚛️ 🤖 — Pre-built React components for AI chat, tool calls, and agent forms.
- [**AI SDK Elements**](https://elements.ai-sdk.dev/components/attachments) 🤖 — Official Vercel AI SDK UI primitives for chat, attachments, and context.
- [**AICSS**](https://www.aicss.dev/components/ai-agent-input) ⚛️ 🎨 🤖 — Copy-paste React UI components tailored for AI agents, approvals, and reasoning.
- [**assistant-ui**](https://www.assistant-ui.com/) ⚛️ 🤖 — Leading open-source React component library for AI chat and agent UIs.
- [**Beautiful UI**](https://www.beautifului.dev/) 🤖 — Crafted UI primitives built specifically for AI-native web interfaces.
- [**Benday**](https://benday.kacemmathlouthi.dev/) 🎞️ 🤖 — Halftone logo animation generator for custom AI thinking indicators.
- [**iOfficeAI/AionUi**](https://github.com/iOfficeAI/AionUi) 🤖 📦 — Open-source unified desktop GUI for running and managing local AI coding agents.
- [**LiveKit Agents UI**](https://livekit.com/products/agents-ui) ⚛️ 🤖 — Pre-built React UI components for real-time voice and multimodal AI agents.
- [**mcpcn**](https://www.mcpcn.dev/docs/blocks/map/map-carousel) 🤖 — UI blocks and interactive components designed for MCP Apps.
- [**SakaniUI**](https://www.sakaniui.com/docs/components/chain-of-thought) ⚛️ 🤖 — React design system featuring AI reasoning and chain-of-thought components.
- [**Scrim UI**](https://scrimui.dev/resources/assistant-ui) ⚛️ 🤖 — Curated directory of modern AI and React component libraries.
- [**theswerd/brainless**](https://github.com/theswerd/brainless) ⚛️ ✨ 🤖 📦 — Claude Code, Codex, and Grok interfaces as shadcn components.
- [**vercel-labs/json-render**](https://github.com/vercel-labs/json-render) 🤖 📦 — The Generative UI framework.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="ai-design-prompts"></a>
### 🪄 AI Design Workspaces & Prompts

_AI-first collaborative design workspaces, spec generators, and curated UI prompt libraries._

- [**Design Prompts**](https://www.designprompts.dev/) 🤖 — AI-powered design style explorer with curated visual aesthetic prompts.
- [**Kite (kite.new)**](https://kite.new/) 🤖 — Collaborative design canvas where AI coding agents draw editable layers through a hosted MCP server.
- [**Lucian UX/UI Prompt**](https://lucianlabs.dev/en/uxui-prompt/) 🤖 — Structured UX/UI design prompt framework for AI coding tools.
- [**marked.dev**](https://marked.dev/) 🤖 — Curated design taste profiles and visual references for coding agents.
- [**Morphen**](https://www.morphen.ai/dashboard) 🤖 — Turn UI designs and visual references into AI-ready implementation specs.
- [**MotionSites AI**](https://motionsites.ai/) 🎞️ 🤖 — Curated premium website design and animation prompts for AI builders.
- [**nexu-io/open-design**](https://github.com/nexu-io/open-design) 🎞️ 🤖 📦 — The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, websites, apps, dashboards, presentations, images, and videos with your team and AI agents. Share work, exchange feedback, and iterate together in one workspace.
- [**TypeUI**](https://www.typeui.sh/) 🎞️ 🤖 — UI component toolkit built for Codex, Claude Code, and Cursor workflows.
- [**VibePrompt**](https://vibeprompts.dev/) 🎨 🤖 — Curated UI prompt library paired with Tailwind CSS component snippets.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="animation-engines"></a>
### ⚡ Animation Engines & Motion Libraries

_Core JavaScript/React animation engines, smooth scroll, Lottie, SVG drawing, and particle systems._

- [**Danilaa1/slot-text**](https://github.com/Danilaa1/slot-text) ⚛️ 🎞️ 📦 — Dependency-free text roll animation for vanilla JS, React, and Vue.
- [**darkroomengineering/lenis**](https://github.com/darkroomengineering/lenis) 🎞️ 📦 — Smooth scroll as it should be.
- [**greensock/GSAP**](https://github.com/greensock/GSAP) 🎞️ 📦 — GSAP (GreenSock Animation Platform), a JavaScript animation library for the modern web.
- [**juliangarnier/anime**](https://github.com/juliangarnier/anime) 🎞️ 📦 — JavaScript animation engine.
- [**LottieFiles**](https://lottiefiles.com/) ⚛️ 🎞️ — Lightweight JSON-based vector animations for web, React, and mobile apps.
- [**Lottieflow**](https://finsweet.com/lottieflow/category) 🎞️ — Free customizable Lottie icon animations curated by Finsweet.
- [**lucasmarkes/hairline**](https://github.com/lucasmarkes/hairline) ⚛️ 🎞️ 📦 — Isometric line figures that answer the pointer. For React and for anything with a DOM.
- [**mattboldt/typed.js**](https://github.com/mattboldt/typed.js) 🎞️ 📦 — A JavaScript Typing Animation Library.
- [**maxwellito/vivus**](https://github.com/maxwellito/vivus) 🎞️ 📦 — JavaScript library to make drawing animation on SVG.
- [**mojs/mojs**](https://github.com/mojs/mojs) 🎞️ 📦 — The motion graphics toolbelt for the web.
- [**motiondivision/motion**](https://github.com/motiondivision/motion) ⚛️ 🎞️ 📦 — A modern animation library for React and JavaScript.
- [**pmndrs/react-spring**](https://github.com/pmndrs/react-spring) ⚛️ 🎞️ 📦 — A spring physics based React animation library.
- [**StewdioAI/blank-page**](https://github.com/StewdioAI/blank-page) 🎞️ 📦 — A repository for expand-motion.
- [**tsparticles/tsparticles**](https://github.com/tsparticles/tsparticles) ⚛️ 🎞️ 📦 — tsParticles - Easily create highly customizable JavaScript particles effects, confetti explosions and fireworks animations and use them as animated backgrounds for your website. Ready to use components available for React.js, Vue.js (2.x and 3.x), Angular, Svelte, jQuery, Preact, Inferno, Solid, Riot and Web Components.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="animated-react-components"></a>
### 🎞️ Animated React & Micro-Interaction Kits

_Copy-paste animated React/Tailwind components, beams, transitions, and tactile micro-interactions._

- [**AIMRAN Library**](https://library.aimran.es/) ⚛️ 🎨 🎞️ — 800+ free animated UI components and micro-effects in HTML, CSS & React.
- [**Amicro**](https://amicro.dev/) ⚛️ 🎞️ — Small, crisp React micro-interaction and motion components.
- [**Animata**](https://animata.design/components) ⚛️ 🎨 🎞️ — Hand-crafted animated Tailwind CSS & React components and interactions.
- [**AnimateKit UI**](https://animateui.xyz/) ⚛️ 🎨 🎞️ — Lightweight open-source React & Tailwind CSS animated UI components.
- [**ApexUI**](https://apex-ui.in/components/dot-wave-background) ⚛️ 🎨 🎞️ — Animated React components and interactive backgrounds for Tailwind CSS.
- [**Bencho**](https://bencho.dev/) ⚛️ 🎞️ — Interactive React UI components and tactile micro-interactions.
- [**beUI**](https://beui.dev/) ⚛️ 🎞️ — Animated UI components for React, Next.js, and React Native.
- [**easeUI**](https://easeui.dev/) ⚛️ 🎞️ — Animated React components and smooth transitions for modern web apps.
- [**Fancy Components**](https://www.fancycomponents.dev/) ⚛️ 🎞️ — Creative, playful animated React components and micro-interactions.
- [**Framer Burn Transition**](https://framer.university/resources/burn-transition-component-for-framer) 🎞️ 🧊 — Shader-based burn transition component resource for Framer.
- [**Hover.dev**](https://www.hover.dev/components/features) ⚛️ 🎨 🎞️ — Animated React and Tailwind CSS components built with Framer Motion.
- [**imskyleen/animate-ui**](https://github.com/imskyleen/animate-ui) ⚛️ ✨ 🎨 🎞️ 📦 — Fully animated, open-source component distribution built with React, TypeScript, Tailwind CSS, Motion, and Shadcn CLI. Browse a list of components you can install, modify, and use in your projects.
- [**Joly UI**](https://www.jolyui.dev/docs/components/creative/animated-beam) ⚛️ 🎨 🎞️ — Creative animated React & Tailwind components including beams and effects.
- [**Kryptonite UI**](https://kryptonite-ui.vercel.app/) ⚛️ 🎨 🎞️ — Animated React components for Next.js and Tailwind CSS.
- [**Libraries.dev**](https://libraries.dev/beam) ⚛️ 🎞️ — Focused animated React micro-components (beams, thinking orbs, indicators).
- [**Motion Brew**](https://motion-brew.com/) ⚛️ 🎨 🎞️ — 100 free animated React components built with Motion and Tailwind.
- [**Motion-Primitives**](https://motion-primitives.com/) ⚛️ 🎨 🎞️ — Open-source React animated UI kit powered by Motion and Tailwind CSS.
- [**OriginKit**](https://www.originkit.dev/) ⚛️ 🎨 🎞️ — Free animated component library for modern React and Tailwind websites.
- [**Planes**](https://useplanes.com/components) ⚛️ 🎞️ — Animated React components with clean motion choreography.
- [**React Bits**](https://reactbits.dev/c/micro) ⚛️ 🎞️ — Open-source library of animated React components and micro-interactions.
- [**Skecher UI**](https://skecher-ui.com/docs) ⚛️ 🎞️ — React motion components and interactive UI primitives.
- [**Transitions.dev**](https://transitions.dev/) 🎞️ 🤖 — UI transitions and motion primitives built for AI agents and web apps.
- [**Tweenly**](https://trytweenly.vercel.app/docs/components/shimmer-text) ⚛️ 🎞️ — Lightweight animated text and UI components for React.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="cursors-scroll-css"></a>
### 🖱️ Cursors, Loaders, Toggles & CSS Effects

_Pure CSS/JS cursor trails, button animations, loaders, theme toggles, and animated backgrounds._

- [**90's Cursor Effects**](https://tholman.com/cursor-effects/) 🎞️ — Playful retro JavaScript cursor trails and pointer micro-effects.
- [**Animated Gradient Background Generator**](https://animated-gradient-background-generator.netlify.app/) 🎨 🎞️ — Visual tool to generate smooth animated CSS gradient backgrounds.
- [**argyleink/prop-for-that**](https://github.com/argyleink/prop-for-that) 🎨 🎞️ 📦 — what JS knows, now CSS knows.
- [**CSS Button Animations (DEV)**](https://dev.to/webdeasy/top-20-css-buttons-animations-f41) 🎨 🎞️ — Collection of 75 animated pure CSS button patterns.
- [**CSS Cursors (Colorion)**](https://csscursors.colorion.co/) 🎨 🎞️ — 39 copy-paste custom CSS cursor effects.
- [**CSS Loaders**](https://css-loaders.com/classic/) 🎨 🎞️ — Hundreds of pure-CSS single-element loading spinners and indicators.
- [**CSS Loaders (Colorion)**](https://cssloaders.colorion.co/) 🎨 🎞️ — 99 pure-CSS copy-paste loading indicators.
- [**CSS Scan Buttons**](https://getcssscan.com/css-buttons-examples) 🎨 🎞️ — 92 copy-paste CSS button designs curated from top web apps.
- [**CSS Text Animations (Prismic)**](https://prismic.io/blog/css-text-animations) 🎨 🎞️ — Curated showcase of 40 creative CSS text animation patterns.
- [**CSS Toggles (Colorion)**](https://toggles.colorion.co/) 🎨 🎞️ — Pure-CSS switch and checkbox toggle snippets.
- [**Cursify**](https://cursify.ui-layouts.com/components/interactive-dots) ⚛️ 🎨 🎞️ — Interactive animated cursor components for React and Tailwind CSS.
- [**DevSnap**](https://devsnap.me/) 🎨 🎞️ 🧊 — Curated collection of free CSS, JavaScript, and Three.js effects with demos.
- [**DhvanilPatel/swarm-cursors**](https://github.com/DhvanilPatel/swarm-cursors) 🎞️ 📦 — Open-source repository DhvanilPatel/swarm-cursors.
- [**FreeFrontend**](https://freefrontend.com/) 🎨 🎞️ 🧊 — Massive curated archive of CSS, JavaScript, GSAP, and Three.js UI examples.
- [**Gradient Buttons (Colorion)**](https://gradientbuttons.colorion.co/) 🎨 🎞️ — Copy-paste gallery of vibrant CSS gradient button styles.
- [**Kinetics (Colorion)**](https://kinetics.colorion.co/) 🎞️ — Spring-physics motion presets and animations for web interfaces.
- [**Math Curve Loaders**](https://paidax01.github.io/math-curve-loaders/) 🎞️ — Mathematical curve-based animated loading indicators for web interfaces.
- [**Pure CSS Animated Gradient (CodePen)**](https://codepen.io/P1N2O/pen/pyBNzX) 🎨 🎞️ — Lightweight pure CSS animated multi-color gradient background snippet.
- [**Slider Revolution CSS Backgrounds**](https://www.sliderrevolution.com/resources/css-animated-background/) 🎨 🎞️ — Curated showcase of CSS animated background code examples.
- [**Toggles.dev**](https://toggles.dev/) ⚛️ 🎞️ — Animated theme toggle switches for React, Svelte, and Vue.
- [**Uiverse**](https://uiverse.io/) 🎨 🎞️ — Community library of open-source CSS and Tailwind UI elements, buttons, and loaders.
- [**WPDean CSS Backgrounds**](https://wpdean.com/css-animated-background/) 🎨 🎞️ — Collection of 47 CSS animated background snippets for web designers.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="3d-webgl-shaders"></a>
### 🧊 3D, WebGL & Shaders

_Three.js, R3F postprocessing, WebGL VFX, shaders, Spline, and AI-to-3D tools._

- [**Alchemist0823/three.quarks**](https://github.com/Alchemist0823/three.quarks) 🧊 📦 — Three.quarks is a general purpose particle system / VFX engine for three.js.
- [**fand/vfx-js**](https://github.com/fand/vfx-js) 🧊 📦 — WebGL effects made easy.
- [**hoainho/img2threejs**](https://github.com/hoainho/img2threejs) 🎞️ 🧊 📦 — Rebuild the object in a reference image as a code-only, procedural, quality-gated, animation-ready Three.js model. Token-efficient image-to-3D.
- [**MetalForge**](https://metalforge.xyz/) ⚛️ 🧊 — Interactive shaders built for SwiftUI, React Native, and Web.
- [**mrdoob/three.js**](https://github.com/mrdoob/three.js) 🧊 📦 — JavaScript 3D Library.
- [**pmndrs/react-postprocessing**](https://github.com/pmndrs/react-postprocessing) ⚛️ 🧊 📦 — Postprocessing for react-three-fiber.
- [**Sandflow-ai/sand3d**](https://github.com/Sandflow-ai/sand3d) 🤖 🧊 📦 — 3D modeling in Python, built for LLMs.
- [**Spline**](https://spline.design/) 🧊 — Browser-based 3D design and interactive WebGL scene tool for the web.
- [**ThreeUI**](https://threeui.com/browse) 🧊 — Curated Three.js components and interactive WebGL shaders.
- [**Vanta.js**](https://www.vantajs.com/?effect=net) 🎞️ 🧊 — Drop-in animated 3D WebGL backgrounds (nets, waves, fog) for websites.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="canvas-physics-creative"></a>
### 🎮 2D Canvas, Physics & Creative Coding

_2D WebGL renderers, creative coding canvases, vector scripting, pixel VFX, and physics engines._

- [**dimforge/rapier**](https://github.com/dimforge/rapier) 🧊 📦 — 2D and 3D physics engines focused on performance.
- [**liabru/matter-js**](https://github.com/liabru/matter-js) 🧊 📦 — a 2D rigid body physics engine for the web ▲● ■.
- [**paperjs/paper.js**](https://github.com/paperjs/paper.js) 🧊 📦 — The Swiss Army Knife of Vector Graphics Scripting – Scriptographer ported to JavaScript and the browser, using HTML5 Canvas. Created by @lehni & @puckey.
- [**patch-gg/pixelfx**](https://github.com/patch-gg/pixelfx) 🧊 📦 — 244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own.
- [**pixijs/pixijs**](https://github.com/pixijs/pixijs) 🧊 📦 — The HTML5 Creation Engine: Create beautiful digital content with the fastest, most flexible 2D WebGL renderer.
- [**processing/p5.js**](https://github.com/processing/p5.js) 🧊 📦 — p5.js is a client-side JS platform that empowers artists, designers, students, and anyone to learn to code and express themselves creatively on the web. It is based on the core principles of Processing. Looking for p5.js 2.0? http://beta.p5js.org.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="flutter-ui"></a>
### 📱 Flutter UI & Packages

_Flutter widget libraries, shadcn/Material/Cupertino kits, styling utilities, and pub.dev packages._

- [**cupertino_native**](https://pub.dev/packages/cupertino_native) 📱 📦 — Flutter/Dart package `cupertino_native` on pub.dev.
- [**fastforge**](https://pub.dev/packages/fastforge) 📱 📦 — Flutter/Dart package `fastforge` on pub.dev.
- [**Flutter Color from Hex**](https://jonas-rodehorst.dev/tools/flutter-color-from-hex) 📱 — Quick converter from hex codes to Dart/Flutter Color constants.
- [**Flutter Gems**](https://fluttergems.dev/widget-library-ui-framework/) 📱 — Curated visual directory of Flutter widget libraries and UI frameworks.
- [**Flutter Mix**](https://www.fluttermix.com/documentation/overview/utility-first) 📱 — Utility-first styling system for building design systems in Flutter.
- [**flutter_launcher_icons**](https://pub.dev/packages/flutter_launcher_icons) 📱 📦 — Flutter/Dart package `flutter_launcher_icons` on pub.dev.
- [**flutter_neumorphic_plus**](https://pub.dev/packages/flutter_neumorphic_plus) 📱 📦 — Flutter/Dart package `flutter_neumorphic_plus` on pub.dev.
- [**flutter_to_debian**](https://pub.dev/packages/flutter_to_debian) 📱 📦 — Flutter/Dart package `flutter_to_debian` on pub.dev.
- [**FlutterBricks**](https://www.flutterbricks.com/preview) 📱 — Pre-built copy-paste Flutter UI widgets, screens, and components.
- [**FlutterLibrary**](https://www.flutterlibrary.com/) 📱 — Directory of Flutter templates, UI kits, widgets, and community packages.
- [**ForUI**](https://forui.dev/) ⚛️ ✨ 📱 — Minimalistic, shadcn-inspired UI widget library built natively for Flutter.
- [**GetWidget**](https://www.getwidget.dev/) 📱 — Open-source Flutter UI library with 1,000+ pre-built widgets.
- [**shadcn_ui**](https://pub.dev/packages/shadcn_ui) ⚛️ ✨ 📱 📦 — Flutter/Dart package `shadcn_ui` on pub.dev.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="icons-svgs"></a>
### 💠 Icons & SVG Libraries

_Static, hover-animated, and morphing vector icon libraries, brand SVG logos, and icon generators._

- [**Boxicons**](https://v2.boxicons.com/) — High-quality web-friendly vector icons built for developers and designers.
- [**CityPulso/PulsoIcon**](https://github.com/CityPulso/PulsoIcon) ⚛️ 🎞️ 📦 — Animated React icons — every Lucide icon plus extra icons and brand logos, each with its own hand-written motion. Drop-in replacement for lucide-react, built on Motion.
- [**Flaticon**](https://www.flaticon.com/) 🎨 — Large searchable database of vector icons and stickers in PNG, SVG, EPS, and CSS.
- [**Font Awesome (cdnjs)**](https://cdnjs.com/libraries/font-awesome) 🎨 — Classic icon library and CSS toolkit served over cdnjs.
- [**Hugeicons**](https://hugeicons.com/icons/stroke-rounded) — Large library of stroke-rounded and duotone icons for UI and web apps.
- [**Hugeicons Animated**](https://hugeicons-animated.com/) ⚛️ 🎞️ — Free animated React icons built on the Hugeicons collection.
- [**IconKitchen**](https://icon.kitchen/) — Web-based app icon generator for Android, iOS, macOS, and web.
- [**IconSax**](https://iconsax.dev/) — 5,900+ open-source free SVG icons in multiple visual weights.
- [**Its Hover**](https://www.itshover.com/icons) ⚛️ 🎞️ — Animated hover-triggered SVG icons for React and modern web apps.
- [**Lordicon**](https://lordicon.com/icons/system/regular) 🎞️ — Library of customizable animated vector icons for web and mobile.
- [**Morphicons**](https://www.morphicons.com/) ⚛️ — SVG icon morphing library for React, Vue, and Svelte.
- [**Svgl**](https://svgl.app/) — Clean searchable library of crisp SVG brand and developer logos.
- [**SYMBL**](https://symbl.cc/) — Searchable Unicode symbols, emojis, arrows, and special character directory.
- [**Tabler Icons**](https://tabler.io/icons) — 4,950+ free pixel-perfect open-source SVG icons for web design.
- [**TechIcons**](https://techicons.dev/icons/fastapi) — Free SVG and transparent PNG developer & framework technology logos.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="colors-gradients-typography"></a>
### 🌈 Colors, Gradients & Typography

_Color palette generators, mesh gradients, background patterns, and curated font pairings._

- [**Color Hunt**](https://colorhunt.co/) — Curated open collection of trendy color palettes for designers and developers.
- [**ColorThemeStudio**](https://colorthemestudio.vercel.app/) — Interactive color theme generator and previewer for web interfaces.
- [**Coolors**](https://coolors.co/) — Fast color palette, gradient, and contrast generator for UI design.
- [**FeralUI Gradients**](https://feralui.dev/gradients) 🎨 🎞️ — Free mesh, grainy, and animated CSS gradient generator.
- [**fffuel cccolor**](https://www.fffuel.co/cccolor/) 🎨 — Interactive HEX, RGB, and HSL color picker and palette utility for CSS.
- [**Fontshare**](https://fontshare.com/) — Free high-quality display and UI font service by Indian Type Foundry.
- [**Fonttrio**](https://www.fonttrio.xyz/) — Curated font pairings and typography combinations for web design.
- [**HTML Color Codes (Shades)**](https://htmlcolorcodes.com/colors/shades-of-blue/) — Reference charts and hex codes for web color shades.
- [**Pattern Craft**](https://patterncraft.fun/) 🎨 — Modern CSS background patterns, grids, and subtle gradient snippets.
- [**Pryzm Gallery**](https://pryzm.design/gallery) 🎨 🧊 — Curated gallery of modern mesh gradients and CSS/WebGL backgrounds.
- [**uiGradients**](https://uigradients.com/#SlightOceanView) 🎨 — Handpicked collection of multi-stop CSS background gradients.
- [**WebGradients**](https://webgradients.com/) 🎨 — Free collection of 180 linear CSS gradients with PNG and Sketch downloads.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="design-inspiration"></a>
### 👀 Design Inspiration & Galleries

_Curated showcases of standout web craft, SaaS landing pages, navbars, and UX flows._

- [**A1 Gallery**](https://www.a1.gallery/) — Curated website design inspiration gallery highlighting top craft.
- [**Awwwards**](https://www.awwwards.com/) — Showcase of award-winning websites, creative coding, and web design trends.
- [**Best Designs On X**](https://bestdesignsonx.com/) — Curated showcase of standout UI/UX design work shared on X.
- [**Codrops**](https://tympanus.net/codrops/) 🧊 — Creative frontend tutorials, experimental WebGL demos, and UI inspiration.
- [**CollectUI**](https://collectui.com/) — Daily UI design inspiration categorized by screen and component type.
- [**Comimi (yui540)**](https://yui540.com/comimi) 🎞️ — Creative Japanese web motion design and kinetic typography showcase.
- [**Craftwork Curated**](https://craftwork.design/curated/websites/) — Handpicked web design and UI/UX inspiration gallery.
- [**Design Engineer Tools**](https://designengineer.tools/) — Curated directory of tools and libraries for design engineers.
- [**Dribbble**](https://dribbble.com/search/logo) 🎞️ — Design community showcasing UI, branding, motion, and logo inspiration.
- [**Godly**](https://godly.website/) — Curated gallery of high-craft modern web design and interaction inspiration.
- [**Mobbin**](https://mobbin.com/discover/apps/ios/latest) — Searchable library of real-world iOS, Android, and web app UX flows.
- [**NameThatUI**](https://namethatui.com/) — Visual glossary helping developers identify standard UI pattern names.
- [**Navbar Gallery**](https://www.navbar.gallery/) — Focused inspiration gallery dedicated to website navigation bars.
- [**One Page Love**](https://onepagelove.com/inspiration) — Curated showcase of single-page website designs and templates.
- [**Saaspo**](https://saaspo.com/) — Curated gallery of top SaaS landing pages and product websites.
- [**Stack Sorted**](https://stacksorted.com/buttons) — Design inspiration gallery organized by UI element type (buttons, navbars, etc.).

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="design-tools-kits"></a>
### 🛠️ Prototyping, UI Kits & Image Tools

_Open-source design tools, mockups, UI kits, illustrations, background removers, and checklists._

- [**Adobe Express Background Remover**](https://www.adobe.com/express/feature/image/remove-background) — Free browser tool to remove image backgrounds cleanly.
- [**ASCII Studio**](https://tool.asciistudio.space/studio) 🎞️ — Interactive web studio for generating ASCII art and animated text graphics.
- [**Canva**](https://www.canva.com/) — Browser-based graphic design tool for decks, social media, and quick mockups.
- [**CleanMock**](https://cleanmock.com/) — Create clean browser and device mockups from screenshots in seconds.
- [**Envato Elements**](https://elements.envato.com/) 🎞️ — Creative asset library for templates, motion graphics, icons, and fonts.
- [**Ezgif**](https://ezgif.com/) 🎞️ — Fast online animated GIF, WebP, and video-to-GIF editor.
- [**FlipaClip**](https://flipaclip.com/) 🎞️ — 2D frame-by-frame animation studio for storyboards and motion sketches.
- [**Freebiesbug**](https://freebiesbug.com/psd-freebies/ui-kits/) — Curated collection of free PSD, Figma, and Sketch UI kits and web resources.
- [**Get Waves**](https://getwaves.io/) — Simple SVG wave generator for modern section dividers and hero backgrounds.
- [**iLoveIMG Background Remover**](https://www.iloveimg.com/remove-background) — Quick online image background removal utility.
- [**Inspeck**](https://www.inspeck.in/) — Web page measurement, spacing, and visual inspection utility.
- [**Kitbitz**](https://kitbitz.art/) — 2,000+ free hand-drawn vector illustrations for websites and apps.
- [**Penpot**](https://penpot.app/) — Open-source collaborative vector design and prototyping platform (Figma alternative).
- [**Photopea**](https://www.photopea.com/) — Full-featured browser photo and PSD/Sketch/XD editor.
- [**Sketch App Sources**](https://www.sketchappsources.com/all-free-sources.html) — Free Sketch UI kits, icons, wireframes, and interface templates.
- [**storytold/figcraft**](https://github.com/storytold/figcraft) 📦 — FigCraft: interface design and prototyping; an open-source, clean-room reimplementation of collaborative design workflows in pure Rust.
- [**thedaviddias/Front-End-Checklist**](https://github.com/thedaviddias/Front-End-Checklist) 🎨 📦 — The essential modern web development and performance checklist for humans and AI agents.
- [**UI Store Design**](https://www.uistore.design/categories/wireframes/page/2/) — Free handpicked UI kits, wireframes, and design assets for web and mobile.
- [**UI8**](https://ui8.net/) 🧊 — Curated marketplace of UI kits, wireframes, 3D assets, and icon packs.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="diagram-tools"></a>
### 📐 Diagrams & Visual Documentation

_Code-driven flowchart, statechart, draw.io, and AI diagramming tools._

- [**DayuanJiang/next-ai-draw-io**](https://github.com/DayuanJiang/next-ai-draw-io) ⚛️ 🤖 📦 — A next.js web application that integrates AI capabilities with draw.io diagrams. This app allows you to create, modify, and enhance diagrams through natural language commands and AI-assisted visualization.
- [**kevintngo/statechart-art**](https://github.com/kevintngo/statechart-art) 📦 — Four statecharts about running a boba shop, drawn by hand in code.
- [**Mermaid Live Editor**](https://mermaid.live/) — Real-time online editor for flowcharts, sequence diagrams, and ERDs.
- [**Napkin AI**](https://www.napkin.ai/) 🤖 — Generate editable diagrams, charts, and explanatory visuals from text.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="skills-frontend-ui"></a>
### 🧩 Skills: Frontend, React & Design Systems

_Agent skills for frontend craft, design systems, Tailwind, React/Next.js, and HTML artifacts._

- [**AI Elements UI Skill**](https://mcpmarket.com/tools/skills/ai-elements-ui-components-1) 🤖 🧩 — Claude Code skill for building interfaces with AI Elements components.
- [**anthropics/skills (frontend-design)**](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) 🤖 🧩 📦 — Anthropic's official skill for building distinctive, production-grade web interfaces without generic AI aesthetics.
- [**ask-sonner (emilkowalski/skills)**](https://www.skills.sh/emilkowalski/skills/ask-sonner) 🤖 🧩 — Installable agent skill `ask-sonner` from `emilkowalski/skills` on skills.sh.
- [**Design System (Everything Claude Code)**](https://lobehub.com/skills/affaan-m-everything-claude-code-design-system) 🎨 🧩 — Agent skill for defining consistent design tokens, components, and spacing scales.
- [**Frontend Design (Everything Claude Code)**](https://lobehub.com/skills/affaan-m-everything-claude-code-frontend-design) 🤖 🧩 — Comprehensive frontend UI design skill for Claude Code and coding agents.
- [**Frontend Design Direction (ECC)**](https://lobehub.com/skills/affaan-m-ecc-frontend-design-direction) 🤖 🧩 — Agent skill guiding cohesive visual direction, typography, and layout hierarchy.
- [**Frontend Responsive Design Skill**](https://mcpmarket.com/tools/skills/frontend-responsive-design) 🧩 — Claude Code skill enforcing responsive layout and breakpoint practices.
- [**Frontend Slides (ECC)**](https://lobehub.com/skills/affaan-m-ecc-frontend-slides) 🎞️ 🧩 — Agent skill for building interactive, animation-rich HTML slide decks.
- [**ImageGen Frontend Web (Taste Skill)**](https://lobehub.com/skills/leonxlnx-taste-skill-imagegen-frontend-web) 🤖 🧩 — Art-directed frontend image generation and visual integration skill for coding agents.
- [**leonxlnx/taste-skill**](https://github.com/leonxlnx/taste-skill) 🤖 🧩 📦 — Agent skills that give coding agents taste: art direction, reference images and a browser check instead of generic AI pages.
- [**Next.js Turbopack (Everything Claude Code)**](https://lobehub.com/skills/affaan-m-everything-claude-code-nextjs-turbopack) ⚛️ 🧩 — Agent skill for Next.js App Router and Turbopack build and dev optimization.
- [**nextlevelbuilder/ui-ux-pro-max-skill**](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 🤖 🧩 📦 — An AI skill that provides design intelligence for building professional UI/UX across multiple platforms.
- [**nexu-io/html-anything**](https://github.com/nexu-io/html-anything) 🎞️ 🤖 🧩 📦 — The agentic HTML editor — your local AI agent writes the HTML, you ship it. 🚀 75 Skills × 9 Surfaces (magazine · deck · poster · XHS / tweet · prototype · data report · Hyperframes) 🛡️ Sandboxed preview · 📤 1-click to WeChat / X / Zhihu / HTML / PNG 🔑 Zero API key — Claude Code / Cursor / Codex / Gemini / Copilot / OpenCode / Qwen / Aider.
- [**pbakaus/impeccable**](https://github.com/pbakaus/impeccable) 🤖 🧩 📦 — The design language that makes your AI harness better at design.
- [**pick-ui-library (emilkowalski/skills)**](https://www.skills.sh/emilkowalski/skills/pick-ui-library) 🤖 🧩 — Installable agent skill `pick-ui-library` from `emilkowalski/skills` on skills.sh.
- [**plannotator/effective-html**](https://github.com/plannotator/effective-html) 🤖 🧩 📦 — Agent skills for useful HTML artifacts, wireframes, interactive prototypes, plans, and diagrams.
- [**React State Management (wshobson)**](https://lobehub.com/skills/wshobson-agents-react-state-management) ⚛️ 🧩 — Agent skill covering idiomatic React state patterns, stores, and server-state architecture.
- [**Responsive Design (wshobson)**](https://lobehub.com/skills/wshobson-agents-responsive-design) 🎨 🧩 — Agent skill for mobile-first responsive layouts, fluid typography, and container queries.
- [**Tailwind Patterns (Resume Matcher)**](https://lobehub.com/skills/srbhr-resume-matcher-tailwind-patterns) 🎨 🧩 — Agent skill documenting clean, reusable Tailwind CSS layout and styling patterns.
- [**UI Skills**](https://www.ui-skills.com/) 🧩 — Opinionated design-engineering skills that improve AI-generated interfaces.
- [**voltagent/awesome-design-md**](https://github.com/voltagent/awesome-design-md) 🤖 🧩 📦 — A collection of DESIGN.md files analysis by popular brand design systems. Drop one into your project and let coding agents generate a matching UI.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="skills-gsap-motion"></a>
### 🌀 Skills: GSAP, Scroll & Motion

_Installable agent skills for GSAP, ScrollTrigger, Motion, smooth scroll, and interactive SVGs._

- [**GSAP Core (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-core) 🎞️ 🧩 — Official GSAP agent skill for tweens, eases, and core animation fundamentals.
- [**GSAP Framework (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-framework) 🎞️ 🧩 — Official GSAP agent skill for integrating GSAP cleanly across frontend frameworks.
- [**GSAP Performance (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-performance) 🎞️ 🧩 — Official GSAP agent skill for 60fps GPU-accelerated animations and avoiding layout thrash.
- [**GSAP Plugins (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-plugins) 🎞️ 🧩 — Official GSAP agent skill covering Flip, MorphSVG, SplitText, and motion plugins.
- [**GSAP React (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-react) ⚛️ 🎞️ 🧩 — Official GSAP agent skill for safe React integration using useGSAP.
- [**GSAP ScrollTrigger (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-scrolltrigger) 🎞️ 🧩 — Official GSAP agent skill for scroll-linked pinning, scrubbing, and triggers.
- [**GSAP Timeline (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-timeline) 🎞️ 🧩 — Official GSAP agent skill for sequencing and orchestrating complex timelines.
- [**GSAP Utils (LobeHub)**](https://lobehub.com/skills/greensock-gsap-skills-gsap-utils) 🎞️ 🧩 — Official GSAP agent skill for utility helpers (clamp, mapRange, selector, wrap).
- [**Hairline Skills**](https://hairline.lucasmarkes.com/skills) ⚛️ 🤖 🧩 — Agent skills for generating interactive isometric pointer-reactive SVG figures.
- [**kubai087/kubai-icons**](https://github.com/kubai087/kubai-icons) 🎞️ 🧩 📦 — A Claude skill that draws dynamic icons in one consistent style, with hover motion or as static SVG.
- [**motiondivision/ai-kit**](https://github.com/motiondivision/ai-kit) 🎞️ 🧩 📦 — A Cursor plugin for Motion.
- [**Scroll Experience (Antigravity)**](https://lobehub.com/skills/sickn33-antigravity-awesome-skills-scroll-experience) 🎞️ 🧩 — Antigravity skill for high-craft scroll-triggered web interactions and motion.
- [**Scroll Experience (davila7)**](https://lobehub.com/skills/davila7-claude-code-templates-scroll-experience) 🎞️ 🧩 — Agent skill for smooth scroll choreography, parallax, and scroll-driven animations.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<a id="skills-3d-diagrams"></a>
### 🗺️ Skills: 3D Web & Diagrams

_Agent skills for 3D WebGL/Spline experiences, draw.io diagrams, architecture visuals, and anatomy reveals._

- [**3D Web Experience (Antigravity)**](https://lobehub.com/skills/sickn33-antigravity-awesome-skills-3d-web-experience) 🧊 🧩 — Antigravity agent skill covering 3D web scenes, shaders, and interactive WebGL UX.
- [**3D Web Experience (davila7)**](https://lobehub.com/skills/davila7-claude-code-templates-3d-web-experience) 🧊 🧩 — Agent skill for crafting interactive 3D web experiences with Three.js and WebGL.
- [**Agents365-ai/drawio-skill**](https://github.com/Agents365-ai/drawio-skill) 🤖 🧩 📦 — Generate draw.io diagrams from natural language — 6 presets, vision self-check + up to 5-round refinement, codebase-to-diagram, 10,000+ official shapes & 321 AI/LLM brand logos. Exports PNG/SVG/PDF/JPG.
- [**Anatomy Reveal (TypingMind)**](https://www.typingmind.com/skills/annnguyentt-anatomy-reveal) 🤖 🧩 — Cross-LLM skill for interactive visual anatomy reveal diagrams.
- [**Anatomy Skill**](https://skills.wheresryan.sh/anatomy) 🧩 — Claude Code skill for generating interactive UI/system anatomy breakdowns.
- [**cathrynlavery/diagram-design**](https://github.com/cathrynlavery/diagram-design) 🎞️ 🧩 📦 — Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 45 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop.
- [**Spline 3D Integration (LobeHub)**](https://lobehub.com/skills/techwavedev-agi-agent-kit-spline-3d-integration) 🤖 🧊 🧩 — Agent skill for integrating interactive Spline 3D scenes into web apps.
- [**tt-a1i/archify**](https://github.com/tt-a1i/archify) 🤖 🧩 📦 — Turn any idea, plan, or codebase into a beautiful interactive diagram. An agent skill for Claude Code, Codex, and more.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- GETTING STARTED -->
## Getting Started

Follow these steps to work with the collection locally, validate edits, or build downstream tools from `data/resources.json`.

### Prerequisites

- **Python 3.9+** (standard library only — zero third-party packages required)
- **Git** (optional: `jq` for ad-hoc CLI filtering)

### Installation

1. Clone the repository:
   ```sh
   git clone https://github.com/aswin402/awesome-ui.git
   cd awesome-ui
   ```
2. Verify the dataset and generated documentation:
   ```sh
   python3 scripts/generate_readme.py --check
   ```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE EXAMPLES -->
## Usage

### Regenerating Documentation

After adding or updating entries in `data/resources.json`, run:

```sh
python3 scripts/generate_readme.py
```

This validates every URL, category, and tag, sorts entries alphabetically, and updates `README.md`, `docs/SCHEMA.md`, and `docs/ARCHITECTURE.md`.

### Querying `data/resources.json`

```sh
# Filter entries in the 'shadcn-ui-blocks' category with jq
jq '.items[] | select(.category == "shadcn-ui-blocks") | {name, url}' data/resources.json

# Find all entries tagged 'react'
jq '.items[] | select(.tags | index("react")) | .name' data/resources.json
```

_For the complete schema specification and programmatic integration examples, see [docs/SCHEMA.md](docs/SCHEMA.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)._

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ARCHITECTURE -->
## Architecture

```text
awesome-ui/
├── data/resources.json            # Single source of truth (metadata, legend, categories, items)
├── scripts/generate_readme.py     # Zero-dependency validator + README/docs generator
├── docs/
│   ├── ARCHITECTURE.md            # System design, CI pipeline, programmatic consumption & troubleshooting
│   └── SCHEMA.md                  # Full JSON schema, category IDs, tag reference & validation rules
├── images/logo.svg                # Repository hero emblem
├── .github/
│   ├── ISSUE_TEMPLATE/            # Submit Resource & Dead Link issue templates
│   ├── PULL_REQUEST_TEMPLATE.md   # Contributor PR checklist
│   └── workflows/                 # PR validation (validate.yml) & weekly link checks (links.yml)
├── CONTRIBUTING.md                # Contribution guidelines
├── LICENSE                        # CC0 1.0 Universal
└── README.md                      # Auto-generated curated directory
```

```text
data/resources.json ──▶ scripts/generate_readme.py ──▶ README.md + docs/*.md ──▶ GitHub Actions CI
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ROADMAP -->
## Roadmap

- [x] Structured JSON dataset (`data/resources.json`) with automated generator
- [x] Automated PR schema/sync validation & weekly `lychee` dead-link checking
- [x] Complete `docs/SCHEMA.md` and `docs/ARCHITECTURE.md` documentation
- [ ] Searchable static web directory powered directly by `data/resources.json`
- [ ] Lightweight MCP server exposing curated search to AI coding agents

See the [open issues](https://github.com/aswin402/awesome-ui/issues) for proposed additions and dead-link reports.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTRIBUTING -->
## Contributing

Contributions are what keep curated collections fresh and valuable. Any high-signal additions or dead-link fixes are **greatly appreciated** — please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b add/resource-name`)
3. Add your entry to `data/resources.json` and run `python3 scripts/generate_readme.py`
4. Verify everything passes (`python3 scripts/generate_readme.py --check`)
5. Commit your Changes (`git commit -m 'Add resource-name'`)
6. Push to the Branch (`git push origin add/resource-name`)
7. Open a Pull Request

### Top contributors:

<a href="https://github.com/aswin402/awesome-ui/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=aswin402/awesome-ui" alt="contrib.rocks image" />
</a>

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- LICENSE -->
## License

Distributed under the **CC0 1.0 Universal** license. See [`LICENSE`](LICENSE) for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTACT -->
## Contact

Maintained by **[@aswin402](https://github.com/aswin402)**

Project Link: [https://github.com/aswin402/awesome-ui](https://github.com/aswin402/awesome-ui)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ACKNOWLEDGMENTS -->
## Acknowledgments

* Inspired by the visual legend & curation format of [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)
* README layout powered by [othneildrew/Best-README-Template](https://github.com/othneildrew/Best-README-Template)
* Link health checking powered by [lycheeverse/lychee](https://github.com/lycheeverse/lychee)
* Badges provided by [Shields.io](https://shields.io) and [Awesome](https://awesome.re)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[awesome-shield]: https://awesome.re/badge-flat2.svg
[awesome-url]: https://awesome.re
[contributors-shield]: https://img.shields.io/github/contributors/aswin402/awesome-ui.svg?style=for-the-badge
[contributors-url]: https://github.com/aswin402/awesome-ui/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/aswin402/awesome-ui.svg?style=for-the-badge
[forks-url]: https://github.com/aswin402/awesome-ui/network/members
[stars-shield]: https://img.shields.io/github/stars/aswin402/awesome-ui.svg?style=for-the-badge
[stars-url]: https://github.com/aswin402/awesome-ui/stargazers
[issues-shield]: https://img.shields.io/github/issues/aswin402/awesome-ui.svg?style=for-the-badge
[issues-url]: https://github.com/aswin402/awesome-ui/issues
[license-shield]: https://img.shields.io/github/license/aswin402/awesome-ui.svg?style=for-the-badge
[license-url]: https://github.com/aswin402/awesome-ui/blob/main/LICENSE
[json-shield]: https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white
[json-url]: https://www.json.org/
[python-shield]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
[python-url]: https://www.python.org/
[gha-shield]: https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white
[gha-url]: https://github.com/features/actions
[md-shield]: https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white
[md-url]: https://www.markdownguide.org/
