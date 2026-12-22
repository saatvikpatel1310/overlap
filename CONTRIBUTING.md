# Contributing

Overlap is a personal project and its code is not open source (see
[LICENSE](LICENSE)), but bug reports and ideas are very welcome. Open an
[issue](https://github.com/saatvikpatel1310/overlap/issues).

## Reporting a problem

Instagram's export comes in several formats and languages and changes now and
then, so the most useful bug report says:

- what you expected, and what Overlap showed instead, including any message
  under the diagram, word for word;
- how you added your export: the zip, the unzipped folder, or files picked
  by hand;
- the export's format (HTML or JSON) and language, and the names of the files
  in `connections/followers_and_following/`;
- your browser and device, for example Safari on iPhone or Chrome on Windows.

Please don't attach your export, paste usernames, or post screenshots that
show them. If one file is the problem, describe its structure with the names
replaced by made-up ones.

## Working on Overlap

To run it, open `index.html` in a browser, or start a local server that opens
it for you (`python3` or `py` instead of `python`, depending on your system):

```bash
python run.py
```

`index.html` is generated, so changes go in `source/`. Building needs Node.js
and Python 3:

```bash
cd source
npm install
python build.py
```

Then copy `dist/index.html` and `dist/NOTICE` to the repository root and
reload. Unchanged source rebuilds the committed `index.html` byte for byte, so
`git diff` shows exactly what your change did.

Ground rules:

- No real Instagram data anywhere: code, issues, test files or screenshots.
  Use invented usernames.
- Overlap makes no network requests. Don't add anything that loads from a CDN
  or calls a server (the page's Content-Security-Policy blocks it anyway).
- Don't edit `index.html` or `NOTICE` by hand. `build.py` and `notices.py`
  generate them.
