# Contributing to Awesome UI

Thanks for helping keep **Awesome UI** high-signal and up to date!

## Quality Guidelines

- **Real value only:** Submit actively maintained UI libraries, motion primitives, icon/color tools, design inspiration galleries, or UI/UX agent skills.
- **No duplicates:** Check `data/resources.json` before submitting.
- **Clean URLs:** Strip all `utm_*`, `ref`, or affiliate query parameters. Link to the project homepage or primary repository rather than an arbitrary subpage.
- **Crisp description:** Keep descriptions to one objective, jargon-free sentence (no promotional superlatives).

## How to Add a Resource

1. Edit `data/resources.json` and append your entry to the `items` array:
   ```json
   {
     "name": "Example UI",
     "url": "https://example.dev/",
     "description": "Concise one-line description of what the library provides.",
     "category": "shadcn-react",
     "tags": ["react", "shadcn", "tailwind"]
   }
   ```
2. Regenerate `README.md` and `docs/` (validates schema against [`docs/SCHEMA.md`](docs/SCHEMA.md) and sorts entries alphabetically):
   ```sh
   python3 scripts/generate_readme.py
   ```
3. Verify CI parity across `README.md` and `docs/*.md`:
   ```sh
   python3 scripts/generate_readme.py --check
   ```
4. Open a Pull Request using the PR template!
