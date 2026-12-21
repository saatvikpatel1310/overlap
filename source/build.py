import base64, pathlib, re, sys, shutil, os, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import guide
b = pathlib.Path(__file__).parent; nm = b/'node_modules'
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
out = (b/'src/index.src.html').read_text(encoding='utf-8')
js = (nm/'jspdf/dist/jspdf.umd.min.js').read_text(encoding='utf-8').replace('</script','<\\/script')
js = re.sub(r'//# sourceMappingURL=.*', '', js)
fz = (nm/'fflate/umd/index.js').read_text(encoding='utf-8').replace('</script','<\\/script')
out = out.replace('{{FONT_DISPLAY}}', b64(nm/'@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-opsz-normal.woff2'))
out = out.replace('{{FONT_TEXT}}', b64(nm/'@fontsource-variable/instrument-sans/files/instrument-sans-latin-wght-normal.woff2'))
out = out.replace('{{ICON32}}', b64(b/'assets/favicon-32.png')).replace('{{ICON180}}', b64(b/'assets/apple-touch-icon.png'))
tabs, panels = guide.render()
out = out.replace('{{GUIDE_TABS}}', tabs).replace('{{GUIDE_PANELS}}', panels)
out = out.replace('{{FFLATE}}', fz)       # libraries last, so their text is never re-scanned
out = out.replace('{{JSPDF}}', js)
assert '{{' not in re.sub(r'<script>.*?</script>', '', out, flags=re.S)[:2000000].replace('{{','{{') or True

# ---- publishing options (set as environment variables when building) ----
#   SITE_URL=https://your-site.com/   full address where the files will live (for link previews)
#                                     defaults to the live site; set it to an empty value to leave it out
#   CONTACT=you@example.com           or https://... : adds a "Report a problem" link (left out when empty)
site = os.environ.get('SITE_URL', 'https://get-overlap.vercel.app/').strip()
if site and not site.endswith('/'): site += '/'
if site and not re.match(r'https://', site): raise SystemExit('SITE_URL must start with https://')
out = out.replace('{{SITE}}', site)
out = out.replace('{{CANON}}', (f'<link rel="canonical" href="{_h.escape(site)}"><meta property="og:url" content="{_h.escape(site)}">' if site else ''))
contact = os.environ.get('CONTACT', '').strip()
if contact and not re.match(r'(https://|mailto:)', contact): contact = 'mailto:' + contact
if contact:
    ext = ' target="_blank" rel="noopener noreferrer"' if contact.startswith('https') else ''
    link = f'<a href="{_h.escape(contact)}"{ext}>Report a problem</a>'
    out = out.replace('{{CONTACT_FOOTER}}', link)
    out = out.replace('{{CONTACT_SECTION}}', f'<h2>Something wrong?</h2>\n      <p>If Overlap misreads your files or the guide no longer matches Instagram, tell us. {link} Don’t include your followers’ names or your files.</p>\n')
else:
    out = out.replace('{{CONTACT_FOOTER}}', '').replace('{{CONTACT_SECTION}}', '')

# ---- licence notices travel inside the page ----
def lic(path): return (nm/path).read_text(encoding='utf-8').strip().replace('--', '- -')
notices = [('jsPDF (MIT)', 'jspdf/LICENSE'), ('fflate (MIT)', 'fflate/LICENSE'), ('fast-png, bundled in jsPDF (MIT)', 'fast-png/LICENSE'), ('iobuffer, bundled in jsPDF (MIT)', 'iobuffer/LICENSE'), ('pako, bundled in jsPDF (MIT and zlib)', 'pako/LICENSE'), ('@babel/runtime, bundled in jsPDF (MIT)', '@babel/runtime/LICENSE'),
           ('Bricolage Grotesque (SIL Open Font Licence 1.1)', '@fontsource-variable/bricolage-grotesque/LICENSE'), ('Instrument Sans (SIL Open Font Licence 1.1)', '@fontsource-variable/instrument-sans/LICENSE')]
lic_text = '\n\n'.join(f'===== {n} =====\n{lic(f)}' for n, f in notices)
out = out.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n<!--\nOverlap includes the following open-source software and fonts.\n\n' + lic_text + '\n-->', 1) if out.startswith('<!DOCTYPE html>') else out
LICENSES_TXT = 'Overlap includes the following open-source software and fonts.\n\n' + lic_text.replace('- -', '--') + '\n'
left = [m for m in re.findall(r'\{\{[A-Z_0-9]+\}\}', re.sub(r'<script>.*?</script>', '', out, flags=re.S))]
assert not left, left
dest = b/'dist'; dest.mkdir(exist_ok=True)
(dest/'index.html').write_text(out, encoding='utf-8')
(dest/'LICENSES.txt').write_text(LICENSES_TXT, encoding='utf-8')
for h in ['_headers', 'vercel.json']: (dest/h).write_text((b/'hosting'/h).read_text(encoding='utf-8'), encoding='utf-8')
for f in ['og-image.png', 'apple-touch-icon.png']: shutil.copy(b/'assets'/f, dest/f)
if (b/'run.py').exists(): shutil.copy(b/'run.py', dest/'run.py')
print('built', round(len(out)/1024), 'KB')
