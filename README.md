<div align="center">

<a href="https://get-overlap.vercel.app/"><img src="og-image.png" alt="Overlap: see who doesn’t follow you back. Two overlapping circles, Following in raspberry and Followers in blue." width="100%"></a>

# Overlap

**See who doesn’t follow you back on Instagram, without giving your password or your data to anyone.**

Drop in the zip Instagram gives you. Overlap compares your followers and following entirely in your browser and gives you clean PDFs, CSVs and a shareable card. Nothing is uploaded, and the page is locked so it *can’t* make network requests.

[![Live demo](https://img.shields.io/badge/Live%20demo-get--overlap.vercel.app-D81B60?style=for-the-badge&logo=vercel&logoColor=white)](https://get-overlap.vercel.app/)

![Network requests: zero](https://img.shields.io/badge/network%20requests-0-2B59FF?style=flat-square)
![Single file](https://img.shields.io/badge/ships%20as-one%20HTML%20file-12172B?style=flat-square)
![Works offline](https://img.shields.io/badge/works-offline-4B1D96?style=flat-square)
![No frameworks](https://img.shields.io/badge/framework-none%20(vanilla%20JS)-586079?style=flat-square)
![Accounts needed](https://img.shields.io/badge/accounts%20needed-none-D81B60?style=flat-square)

[**Try it live**](https://get-overlap.vercel.app/) · [How it works](#how-it-works) · [Privacy model](#privacy-model) · [Run it locally](#run-it-locally) · [Build from source](#build-from-source)

</div>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/compared-dark.png">
  <img src="docs/screenshots/compared-light.png" alt="Overlap after loading an export: a filled Venn diagram showing 303 accounts that don’t follow you back, 1,212 that follow each other, and 81 you don’t follow back." width="100%">
</picture>

<sub>Screenshots use a generated demo export with fictional usernames. The diagram follows your GitHub theme: switch between light and dark to see both.</sub>

---

## Table of contents

- [Why I built it](#why-i-built-it)
- [Features](#features)
- [Tour](#tour)
- [How to use it](#how-to-use-it)
- [Privacy model](#privacy-model)
- [How it works](#how-it-works)
- [Tech stack](#tech-stack)
- [Design and accessibility](#design-and-accessibility)
- [Project structure](#project-structure)
- [Run it locally](#run-it-locally)
- [Build from source](#build-from-source)
- [Deploy](#deploy)
- [Browser support](#browser-support)
- [Credits and licences](#credits-and-licences)
- [Author](#author)

---

## Why I built it

Every “who unfollowed me” app works the same way: it asks for your Instagram password, logs in as you, and scrapes your account. That breaks Instagram’s terms, often gets accounts flagged, and hands your login to a stranger.

You don’t need any of that. Instagram already lets you **export your own followers and following lists**. The only problem is that the export is a zip full of raw HTML or JSON files that nobody wants to read.

Overlap turns that export into answers. It runs entirely in your browser: no server, no account, no password, no tracking. You can even turn your Wi-Fi off and it still works.

## Features

| | |
|---|---|
| 🔒 **Private by design** | The page ships a Content Security Policy with `connect-src 'none'`, so the browser itself refuses every outgoing request. Your files are read in the tab and never leave it. |
| 📦 **Takes whatever you have** | Drop the **zip** Instagram gives you, the **unzipped folder**, or just the **two loose files**. HTML, JSON and plain-text exports all work. |
| 🧠 **Figures out which file is which** | Recognises followers and following lists from the page title, first line or file name, in several languages. If it isn’t sure, it asks you instead of guessing. |
| ⭕ **Live Venn diagram** | The hero diagram *is* the drop target. It fills in as each file lands, and clicking a region jumps to that list. |
| 📋 **Three lists** | *Don’t follow you back*, *Follow each other* and *You don’t follow back*, each searchable, sorted A to Z, and linking to the Instagram profile. |
| 📄 **Clean PDF reports** | Letter-size PDFs with a three-column, numbered, clickable name grid, running headers and page numbers. They’re generated on your device with jsPDF. |
| 📊 **CSV and clipboard** | Export any list to CSV (spreadsheet formula injection is defused) or copy all names in one click. |
| 🖼️ **Share card** | A 1080×1350 image with your three numbers and **no usernames**, in light or dark, ready for Stories. Uses the native share sheet where it’s available. |
| 🖨️ **Print stylesheet** | Printing gives you tidy multi-column lists, one per page, with no buttons or chrome. |
| 📱 **Step-by-step guide** | A built-in “Get your files” guide for **Computer** (21 steps, 30 annotated screenshots), **iPhone & iPad**, and **Android**. It opens the right tab for your device automatically. |
| 🌗 **Light and dark mode** | Follows your system setting, remembers your choice, and never flashes the wrong theme on load. |
| ♿ **Accessible** | Keyboard-operable tabs and diagram, live-region announcements, visible focus, 44 px touch targets, reduced-motion support and full alt text. |
| ✈️ **Offline and self-contained** | One HTML file holds everything: fonts, libraries, icons and guide screenshots. Double-click it and it works with no internet. |

## Tour

### Compare

Drop your export onto the circles. Both circles fill in, the counts land in each region, and the full lists appear underneath.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/results-dark.png">
  <img src="docs/screenshots/results-light.png" alt="The results section: a search box, buttons to download both PDFs, share, print or start over, and three columns of names with big counts 303, 1,212 and 81." width="100%">
</picture>

### Export

<table>
  <tr>
    <td width="42%" valign="top">
      <img src="docs/screenshots/pdf-page.png" alt="Page one of the generated PDF: title Doesn’t follow you back, 303 accounts, and a three-column numbered list of usernames.">
      <p align="center"><sub><b>PDF report</b>: numbered, alphabetical, every name links to the profile.</sub></p>
    </td>
    <td width="58%" valign="top">
      <img src="docs/screenshots/share-cards.png" alt="Two share cards side by side, light and dark, each reading My Instagram, overlapped, with a Venn diagram of the three counts.">
      <p align="center"><sub><b>Share card</b>: counts only, never usernames. Light or dark.</sub></p>
    </td>
  </tr>
</table>

### Get your files

Instagram buries the export several menus deep, so Overlap includes a full walkthrough with annotated screenshots (personal details redacted).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/guide-dark.png">
  <img src="docs/screenshots/guide-light.png" alt="The guide page titled How to actually get your files, with tabs for Computer, iPhone and iPad, and Android, and a table of contents for the three parts." width="100%">
</picture>

### On your phone, in light or dark

<img src="docs/screenshots/mobile.png" alt="Four phone screenshots: the home page and the filled diagram in light mode, then the filled diagram and the results list in dark mode." width="100%">

### Before you add anything

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/hero-dark.png">
  <img src="docs/screenshots/hero-light.png" alt="Overlap’s home page before any files are added: the headline See who doesn’t follow you back, a Choose files button, and two empty dashed circles that say Drop file here." width="100%">
</picture>

## How to use it

1. **Request your data from Instagram.** Go to *Settings → Accounts Center* (called *Meta Account* on desktop) *→ Your information and permissions → Export your information → Create export*. Choose **Export to device**, set *Customize information* to only **Followers and following**, and set *Date range* to **All time**. The in-app [guide](https://get-overlap.vercel.app/#/guide) walks through every screen.
2. **Download the zip** when Instagram tells you it’s ready, usually by email. You have four days to download it.
3. **Drop the zip onto Overlap**, or click **Choose files**. You don’t need to unzip it.
4. **Read, search, export.** Click any part of the diagram to jump to that list, then download the PDFs, CSVs or share card.

> [!TIP]
> Overlap also accepts the unzipped folder, or `followers_1.html` + `following.html` picked by hand. If your export is split across `followers_1`, `followers_2` and so on, add them all and they’re merged.

## Privacy model

Privacy isn’t a promise in a policy here. The browser enforces it.

**1. The page can’t talk to the network.** Near the top of `<head>` is a Content Security Policy:

```html
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline';
  style-src 'unsafe-inline'; font-src data:; img-src data: blob:; connect-src 'none';
  form-action 'none'; base-uri 'none'; frame-src 'none'; object-src 'none'; worker-src 'none'; ...">
```

`default-src 'none'` and `connect-src 'none'` mean `fetch`, `XMLHttpRequest`, WebSockets, beacons, form posts and external scripts, styles, fonts and images are all blocked by the browser itself, not just avoided by the code.

**2. Everything is inlined.** Fonts, the jsPDF and fflate libraries, icons and every guide screenshot are embedded as `data:` URIs, so the page never *needs* a network request after it loads.

**3. Nothing is stored.** The only thing saved is your light/dark preference in `localStorage`. There are no cookies, analytics, accounts or ads.

**4. Hosting adds defence in depth.** On Vercel, `vercel.json` adds `X-Frame-Options: DENY`, `frame-ancestors 'none'`, HSTS, `nosniff`, `Referrer-Policy: no-referrer`, a locked-down `Permissions-Policy`, and `Cross-Origin-Opener-Policy: same-origin`.

> [!NOTE]
> **Check it yourself.** Open Overlap, turn off Wi-Fi, and drop in your files: it still works. Or open DevTools → Network before dropping files: no requests appear.

The only time anything leaves your device is when *you* click a username, which opens that profile on Instagram like any normal link.

## How it works

```mermaid
flowchart LR
    A["Drop or pick<br/>zip · folder · files"] --> B{"Zip?<br/>(PK magic bytes)"}
    B -- yes --> C["fflate.unzipSync<br/>extract only list files"]
    B -- no --> D
    C --> D["Classify<br/>title → first line → file name"]
    D -- unsure --> E["Ask the user<br/>Following or Followers?"]
    D -- known --> F["Parse<br/>HTML · JSON · text"]
    E --> F
    F --> G["Dedupe<br/>case-insensitive"]
    G --> H["Set comparison<br/>O(n)"]
    H --> I["Venn diagram<br/>+ three lists"]
    I --> J["PDF · CSV · Copy<br/>Print · Share card"]
```

### 1. Ingest: zip, folder or loose files

- **Zip detection** checks the `.zip` extension *and* the `PK\x03\x04` magic bytes, so renamed zips still work.
- **Selective unzip.** `fflate.unzipSync` runs with a `filter` callback, so only `followers_N` and `following` files (`.html`/`.json`) are decompressed. Even if you exported everything, your photos and messages are never inflated in memory. Entries over 300 MB and macOS `__MACOSX/` junk are skipped. If nothing matches, it falls back to any file inside `followers_and_following/`.
- **Folder drops** walk the directory tree with `webkitGetAsEntry()`. They skip `media/`, `messages/`, `posts/` and similar folders, and cap the depth and entry count so a huge folder can’t hang the tab.

### 2. Classify: which list is this?

Instagram has changed file names and formats several times, and exports come in many languages, so classification checks three signals in order:

1. the HTML `<title>`,
2. the first non-empty line (for text exports),
3. the file name.

It matches words for *followers* and *following* in **English, Spanish, Portuguese, Italian, French, German, Russian, Korean, Japanese and Chinese**. The English rule is deliberately narrow: `followe…` means followers and `followi…` means following, so *unfollowed* and *follow requests* don’t match. Lists that are clearly something else (pending requests, close friends, blocked, hashtags…) are skipped. If a file has usernames but its type is still ambiguous, **Overlap asks you** rather than guessing wrong.

### 3. Parse: three formats

| Format | How usernames are found |
|---|---|
| **JSON** | Recursively walks the tree for `string_list_data`, using `value`, falling back to the profile `href` (including the newer `/_u/username` form), then `title`. |
| **HTML** | Extracts every `instagram.com/…` link and maps it to a username, ignoring reserved paths like `/p/`, `/reels/` and `/explore/`. |
| **Plain text** | Finds date lines (`Jan 03, 2024`) and takes the username or profile URL just above each one, or reads one username per line. |

Usernames are validated against Instagram’s rules (`[A-Za-z0-9._]{1,30}`) and de-duplicated case-insensitively.

### 4. Compare

Both lists become lowercase `Set`s, so every membership check is O(1):

```js
notBack = following.filter(x => !followers.has(x))   // you follow them, they don't follow you
fans    = followers.filter(x => !following.has(x))   // they follow you, you don't follow them
mutual  = following.filter(x =>  followers.has(x))   // follow each other
```

Each list is then sorted with `localeCompare` (case-insensitive). Thousands of accounts compare instantly.

### 5. Output

- **PDF**: drawn with jsPDF on US Letter. The name grid reads *down* each column, so the alphabet runs naturally. Long usernames shrink to fit before they’re ever truncated. Every name is a clickable link, and every page gets a footer with “Page X of Y”.
- **CSV**: `username,profile_url`. Cells are quoted where needed, and anything starting with `= + - @` is prefixed so spreadsheets can’t run it as a formula.
- **Share card**: drawn on a `<canvas>` with the site’s own fonts and the same `multiply` / `screen` blend modes as the live diagram, then exported as a PNG. Sharing uses `navigator.share` with files where supported.
- **Copy**: uses the Clipboard API, falling back to `execCommand('copy')` on older browsers.

## Tech stack

| Layer | Choice | Why |
|---|---|---|
| UI | Vanilla **HTML, CSS and JavaScript** | No framework, no build-time runtime, nothing to update. About 1,200 lines of source. |
| Zip | [**fflate**](https://github.com/101arrowz/fflate) | Fast, tiny, synchronous unzip with per-entry filtering. |
| PDF | [**jsPDF**](https://github.com/parallax/jsPDF) | Client-side PDF generation with links and transparency. |
| Type | [**Bricolage Grotesque**](https://github.com/ateliertriay/bricolage) + [**Instrument Sans**](https://github.com/Instrument/instrument-sans) | Variable fonts, inlined as WOFF2. |
| Build | **Python** (`build.py`, `guide.py`) | Inlines fonts, libraries, icons and screenshots into a single HTML file, and generates the guide from structured data. |
| Assets | **Playwright** (`make_assets.py`) | Renders the favicon, touch icon and Open Graph image from HTML with the site’s real fonts. |
| Hosting | **Vercel** (static) | Serves the files with security headers from `vercel.json`. |

## Design and accessibility

- **The diagram is real CSS.** Two absolutely positioned circles. The overlap colour comes from `mix-blend-mode: multiply` in light mode and `screen` in dark mode, inside an `isolation: isolate` container. Numbers scale with **container query units** (`cqw`), so the diagram looks right at any size.
- **The diagram is clickable without extra elements.** Hit-testing uses the circle geometry (distance from each centre), so the lens-shaped middle region works precisely.
- **No theme flash.** A tiny inline script sets `data-theme` and the current view before the first paint.
- **Three views in one page.** `#/`, `#/guide/<device>` and `#/privacy` are handled by a small hash router that updates the title, `aria-current` and focus on every navigation.
- **Keyboard and screen readers.** The guide tabs follow the WAI-ARIA tabs pattern (arrow keys, Home and End). The diagram exposes real buttons for each region. Results are announced through a polite live region. Headings receive focus on navigation.
- **Respectful motion.** All animation is disabled under `prefers-reduced-motion: reduce`.
- **Touch-friendly.** On coarse pointers, interactive targets are at least 44 px tall.
- **Print-ready.** A dedicated print stylesheet removes the chrome and lays the names out in columns.

## Project structure

The repository root *is* the deployed site. The source that builds it lives in `source/`.

```text
overlap/
├── index.html               # The entire app: built, self-contained (~2 MB, fonts, libraries and images inlined)
├── og-image.png             # 1200×630 link-preview image
├── apple-touch-icon.png     # iOS home-screen icon
├── LICENSES.txt             # Third-party licence notices (jsPDF, fflate, fonts…)
├── vercel.json              # Security and caching headers for Vercel
├── .vercelignore            # Keeps source/, docs/ and helper files off the live site
├── run.py                   # One-command local server that opens the app in your browser
├── docs/screenshots/        # Images used in this README
└── source/
    ├── src/index.src.html   # The page: markup, styles and all app logic, with {{PLACEHOLDERS}}
    ├── guide.py             # The "Get your files" guide as structured data, rendered to HTML
    ├── guide/01–30.webp     # Annotated guide screenshots (personal details redacted)
    ├── build.py             # Inlines everything into dist/index.html
    ├── make_assets.py       # Renders favicon, touch icon and OG image with Playwright
    ├── assets/              # Generated icons and preview image
    ├── hosting/             # vercel.json and _headers (Netlify / Cloudflare Pages)
    └── package.json         # jsPDF, fflate and the two font packages
```

## Run it locally

**Option 1: just open it.** Download or clone the repo and double-click `index.html`. That’s it. It works offline from `file://`.

**Option 2: local server.**

```bash
git clone https://github.com/saatvikpatel1310/overlap.git
cd overlap
python run.py        # or: python3 run.py  /  py run.py on Windows
```

`run.py` starts a server on a free port on `127.0.0.1`, opens your browser, and stops with <kbd>Ctrl</kbd>+<kbd>C</kbd>.

## Build from source

Requirements: **Node.js** (for the npm packages) and **Python 3**.

```bash
cd source
npm install
python build.py            # writes dist/: index.html, LICENSES.txt, vercel.json, _headers and images
cp dist/index.html ..      # publish: the repo root is the deployed site
```

The build is deterministic: building an unchanged `source/` reproduces the committed `index.html` byte for byte.

Two optional environment variables customise the build:

| Variable | Effect |
|---|---|
| `SITE_URL` | Full `https://` address of the deployed site. Adds the canonical link, `og:url`, and absolute `og:image` / `twitter:image` URLs so link previews work. Defaults to `https://get-overlap.vercel.app/`; set it to an empty value to leave these tags out. |
| `CONTACT` | An email address or `https://` link. Adds a “Report a problem” link to the footer and privacy page. |

```bash
# macOS / Linux
SITE_URL=https://your-domain.example/ python3 build.py

# Windows PowerShell
$env:SITE_URL="https://your-domain.example/"; python build.py
```

To change something, edit `source/src/index.src.html` (page, styles, logic) or `source/guide.py` (guide text), then build again. `make_assets.py` redraws the icons and preview image (needs Playwright).

## Deploy

Overlap is plain static files, so it runs on any host.

**Vercel** (what the live site uses):

1. Put the built files at the top level of a GitHub repository. This repo is already laid out that way, and `.vercelignore` keeps `source/` and `docs/` off the live site.
2. In Vercel: **Add New → Project**, import the repository, set **Framework Preset** to **Other**, and leave the build command and output directory empty.
3. Deploy. `vercel.json` adds these headers:

| Header | Value |
|---|---|
| `Content-Security-Policy` | `frame-ancestors 'none'` (plus the strict policy in the page itself) |
| `X-Frame-Options` | `DENY` |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `no-referrer` |
| `Permissions-Policy` | camera, microphone, geolocation, payment, USB and FLoC all disabled |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |
| `Cross-Origin-Opener-Policy` | `same-origin` |

**Netlify / Cloudflare Pages** read the `_headers` file that the build writes. **GitHub Pages** ignores both files, and the page still works, protected by its own CSP.

## Browser support

Any current version of **Chrome, Edge, Firefox or Safari**, on desktop and mobile. The layout uses modern CSS (`color-mix()`, container query units, `:focus-visible`, `<dialog>`), so very old browsers will look plainer but still load your files. Drag-and-drop of whole folders needs a desktop browser. On phones, use **Choose files** and pick the zip.

## Credits and licences

- [jsPDF](https://github.com/parallax/jsPDF) and [fflate](https://github.com/101arrowz/fflate): MIT
- [Bricolage Grotesque](https://github.com/ateliertriay/bricolage) and [Instrument Sans](https://github.com/Instrument/instrument-sans): SIL Open Font License 1.1

Full licence texts are in [`LICENSES.txt`](LICENSES.txt) and are also embedded at the top of `index.html`.

Overlap’s own code doesn’t have an open-source licence yet, so all rights are reserved.

Overlap is not affiliated with, or endorsed by, Instagram or Meta. *Instagram* is a trademark of Meta Platforms, Inc.

## Author

Designed and built by **Saatvik Patel** ([@saatvikpatel1310](https://github.com/saatvikpatel1310)). Started November 15, 2026.

<div align="center">
<sub>If Overlap saved you from handing your password to a sketchy app, consider giving the repo a ⭐</sub>
</div>
