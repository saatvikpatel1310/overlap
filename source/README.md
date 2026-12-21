# Overlap: source

## Build
1. `npm install` (once)
2. `python3 build.py` writes everything to publish into `dist/`

For your real site, set these when building (both optional):

    SITE_URL=https://your-project.vercel.app/  CONTACT=you@example.com  python3 build.py

Windows PowerShell:

    $env:SITE_URL="https://your-project.vercel.app/"; $env:CONTACT="you@example.com"; python build.py

- `SITE_URL` makes link previews work and adds the canonical address. Use your final address (a custom domain if you have one).
- `CONTACT` adds a "Report a problem" link (email address or https:// link). Leave it out and no link shows.

## Publish on Vercel
`dist/` includes a `vercel.json` that adds security headers.
1. Put the contents of `dist/` in a GitHub repository (the files at the top level, not inside a folder), or use the Vercel CLI from inside `dist/`.
2. In Vercel: Add New, Project, import the repository. Framework Preset: Other. Leave Build Command and Output Directory empty (it's plain static files). Deploy.
3. Vercel gives you an address like `https://your-project.vercel.app`. If it differs from the one you built with, run the build again with the right `SITE_URL` and redeploy.

Other hosts: Netlify and Cloudflare Pages read `_headers`. GitHub Pages ignores both and still works.

## Change something
Edit `src/index.src.html` (page, styles, logic) or `guide.py` (guide text), then build again. `make_assets.py` redraws the preview image and icons (needs Pillow). `guide/` holds the Computer-tab screenshots.

`LICENSES.txt` has notices for the libraries and fonts. Keep it with `index.html`. You haven't picked a licence for Overlap itself; until you add one, others have no permission to reuse your code.
