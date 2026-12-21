# Overlap: source

Everything that builds the site at the repository root. The full project write-up is in the [main README](../README.md).

## Build

1. `npm install` (once)
2. `python build.py` (or `python3` / `py`) writes everything to publish into `dist/`
3. Copy `dist/index.html` to the repository root (copy the other `dist/` files too if you changed them)

Building unchanged source reproduces the committed `index.html` byte for byte.

Both settings are optional:

    SITE_URL=https://your-site.example/  CONTACT=you@example.com  python3 build.py

Windows PowerShell:

    $env:SITE_URL="https://your-site.example/"; $env:CONTACT="you@example.com"; python build.py

- `SITE_URL` makes link previews work and adds the canonical address. It defaults to `https://get-overlap.vercel.app/`. Set it to an empty value to leave those tags out.
- `CONTACT` adds a "Report a problem" link (email address or https:// link). Leave it out and no link shows.

## What's here

| Path | What it is |
|---|---|
| `src/index.src.html` | The page: markup, styles and all logic. `{{PLACEHOLDERS}}` are filled in by `build.py`. |
| `guide.py` | Text and structure of the "Get your files" guide. `build.py` renders it to HTML. |
| `guide/` | The Computer tab's screenshots, inlined as WebP. |
| `build.py` | Inlines fonts, jsPDF, fflate, icons, the guide and licence notices into one HTML file. |
| `make_assets.py` | Redraws `assets/` (favicon, touch icon, link-preview image) with Playwright. |
| `hosting/` | `vercel.json` (Vercel) and `_headers` (Netlify, Cloudflare Pages) with security headers. |

## Licences

`LICENSES.txt` has the notices for the bundled libraries and fonts. Keep it next to `index.html`. Overlap itself has no open-source licence yet, so all rights are reserved.
