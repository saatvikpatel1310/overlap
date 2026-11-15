# Overlap

**Easiest:** double-click `index.html`. It works by itself, offline.

## Put it on Vercel
1. Build with your address (see `overlap-source.zip`, its README has the one command), then take the files from `dist/`.
2. Put those files at the top level of a GitHub repository, then in Vercel choose Add New, Project, import it, set Framework Preset to Other, and Deploy. `vercel.json` adds the security headers.

Overlap makes no network connections: the page tells the browser to refuse them. To check, turn off Wi-Fi and use it.
