"""Builds NOTICE: every third-party component that ends up inside index.html, with its licence
text copied from node_modules or from the bundled code itself, never retyped. build.py calls this."""
import json, pathlib, re

HERE = pathlib.Path(__file__).parent
NM = HERE / 'node_modules'
RULE = '=' * 79


def _read(path):
    return (NM / path).read_text(encoding='utf-8').replace('\r\n', '\n').strip()


def _repo(name):
    j = json.loads(_read(f'{name}/package.json'))
    r = j.get('repository')
    url = (r.get('url') if isinstance(r, dict) else r) or j.get('homepage', '')
    url = re.sub(r'^git\+', '', url)
    url = re.sub(r'\.git$', '', url)
    if re.fullmatch(r'[\w.-]+/[\w.-]+', url):          # "owner/repo" shorthand
        url = 'https://github.com/' + url
    return url


def _section(title, url, body):
    head = f'{RULE}\n{title}\n{url}\n{RULE}' if url else f'{RULE}\n{title}\n{RULE}'
    return f'{head}\n\n{body}\n'


def _zlib_notice():
    """pako's zlib port carries zlib's licence in its source headers rather than in LICENSE."""
    lines = _read('pako/lib/zlib/deflate.js').split('\n')
    start = next(i for i, l in enumerate(lines) if l.startswith('//'))
    out = []
    for l in lines[start:]:
        if not l.startswith('//'):
            break
        out.append(l[3:] if l.startswith('// ') else l[2:])
    return '\n'.join(out).strip()


def _jspdf_embedded():
    """The licence comments jsPDF's own build carries for the code it includes, exactly as they appear."""
    s = _read('jspdf/dist/jspdf.umd.min.js')
    return [m.group(0) for m in re.finditer(r'/\*[*!][\s\S]*?\*/', s) if '@license' in m.group(0)]


def _ofl(path):
    """Splits a Fontsource LICENSE into its copyright line(s) and the SIL OFL text that follows."""
    t = _read(path)
    i = t.index('-----------------------------------------------------------')
    copyright_lines = t[:t.index('This Font Software is licensed')].strip()
    return copyright_lines, t[i:]


def build():
    parts = ["Overlap includes the third-party components below. Each remains under its own\n"
             "license, reproduced here as those licenses require. Nothing in Overlap's own\n"
             "LICENSE restricts the rights these licenses grant.\n\n"
             "All of them are inlined into index.html. Overlap loads nothing from a CDN or\n"
             "any other server.\n"]

    parts.append(_section('jsPDF (inlined into index.html; makes the PDFs)', _repo('jspdf'), _read('jspdf/LICENSE')))
    parts.append(_section('fflate (inlined into index.html; opens zip files)', _repo('fflate'), _read('fflate/LICENSE')))
    parts.append(_section('fast-png (bundled inside jsPDF)', _repo('fast-png'), _read('fast-png/LICENSE')))
    parts.append(_section('iobuffer (bundled inside jsPDF, used by fast-png)', _repo('iobuffer'), _read('iobuffer/LICENSE')))
    parts.append(_section('pako (bundled inside jsPDF, used by fast-png)', _repo('pako'),
                          _read('pako/LICENSE') + '\n\n'
                          'pako is a port of zlib. Its zlib code carries this notice\n'
                          '(from pako/lib/zlib/deflate.js):\n\n' + _zlib_notice()))
    parts.append(_section('@babel/runtime helpers (bundled inside jsPDF)', _repo('@babel/runtime'), _read('@babel/runtime/LICENSE')))

    embedded = _jspdf_embedded()
    parts.append(_section(
        "Notices inside jsPDF's build (jspdf/dist/jspdf.umd.min.js)", None,
        "jsPDF's build includes code by several authors. It carries the licence\n"
        f"comments below ({len(embedded)} in all), reproduced exactly as they appear in the build.\n"
        "They also travel with the build inside index.html.\n\n" + '\n\n'.join(embedded)))

    bg_copy, ofl = _ofl('@fontsource-variable/bricolage-grotesque/LICENSE')
    is_copy, ofl2 = _ofl('@fontsource-variable/instrument-sans/LICENSE')
    assert ofl == ofl2, 'the two fonts ship different OFL texts: list them separately'
    parts.append(_section(
        'Bricolage Grotesque and Instrument Sans (inlined into index.html as WOFF2)', None,
        f'Bricolage Grotesque\n{bg_copy}\n\nInstrument Sans\n{is_copy}\n\n'
        'These Font Software files are licensed under the SIL Open Font License,\n'
        'Version 1.1, copied below.\n\n' + ofl))

    parts.append(_section(
        'Instagram screenshots (in the "Get your files" guide)', None,
        "The guide includes screenshots of Instagram's website, with personal details\n"
        "covered, to show where Instagram's export settings are. Instagram's interface\n"
        'belongs to Meta Platforms, Inc. and is not covered by Overlap\'s LICENSE.'))
    return '\n'.join(parts)


if __name__ == '__main__':
    print(build())
