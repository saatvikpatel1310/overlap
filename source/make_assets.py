"""Makes the PNG icons and the link-preview image with the site's own fonts (run once; build.py picks them up)."""
import base64, pathlib, asyncio
from playwright.async_api import async_playwright
b = pathlib.Path(__file__).parent; nm = b/'node_modules'; out = b/'assets'; out.mkdir(exist_ok=True)
f64 = lambda p: base64.b64encode(p.read_bytes()).decode()
disp = f64(nm/'@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-opsz-normal.woff2')
text = f64(nm/'@fontsource-variable/instrument-sans/files/instrument-sans-latin-wght-normal.woff2')
FONTS = f'''@font-face{{font-family:"BG";font-weight:200 800;src:url(data:font/woff2;base64,{disp}) format("woff2")}}
@font-face{{font-family:"IS";font-weight:400 700;src:url(data:font/woff2;base64,{text}) format("woff2")}}'''
ICON = lambda s: f'''<!doctype html><meta charset=utf-8><style>html,body{{margin:0;background:#F4F5FA}}svg{{display:block}}</style>
<svg width="{s}" height="{s}" viewBox="0 0 100 100"><rect width="100" height="100" fill="#F4F5FA"/><g style="isolation:isolate"><circle cx="39" cy="50" r="27" fill="#D81B60"/><circle cx="61" cy="50" r="27" fill="#2B59FF" style="mix-blend-mode:multiply"/></g></svg>'''
OG = f'''<!doctype html><meta charset=utf-8><style>{FONTS}
html,body{{margin:0}}body{{width:1200px;height:630px;background:#F4F5FA;position:relative;overflow:hidden;font-family:IS,sans-serif;color:#12172B}}
.mark{{position:absolute;left:72px;top:60px;display:flex;align-items:center;gap:14px;font:700 40px/1 BG;letter-spacing:-.02em}}
h1{{position:absolute;left:72px;top:210px;margin:0;width:560px;font:700 84px/1.02 BG;letter-spacing:-.035em}}
p{{position:absolute;left:72px;top:488px;width:520px;margin:0;font:500 28px/1.35 IS;color:#586079}}
.v{{position:absolute;left:640px;top:120px;width:500px;height:390px;isolation:isolate}}
.c{{position:absolute;width:300px;height:300px;border-radius:50%;top:45px}}
.a{{left:20px;background:#D81B60}}.b{{left:180px;background:#2B59FF;mix-blend-mode:multiply}}
.t{{position:absolute;font:700 30px/1 BG;letter-spacing:-.02em}}
.n{{position:absolute;color:#fff;text-align:center;font:700 70px/1 BG;letter-spacing:-.04em;width:150px}}
.n small{{display:block;font:500 17px/1.2 IS;letter-spacing:0;margin-top:6px}}
</style><body>
<div class="mark"><svg width="68" height="48" viewBox="0 0 34 24"><g style="isolation:isolate"><circle cx="12" cy="12" r="11" fill="#D81B60"/><circle cx="22" cy="12" r="11" fill="#2B59FF" style="mix-blend-mode:multiply"/></g></svg>Overlap</div>
<h1>See who doesn’t follow you back.</h1>
<p>Drop in the zip Instagram gives you. Two clean PDFs. Nothing leaves your device.</p>
<div class="v"><div class="t" style="left:70px;top:0;color:#D81B60">Following</div><div class="t" style="left:330px;top:0;color:#2B59FF">Followers</div>
<div class="c a"></div><div class="c b"></div>
<div class="n" style="left:25px;top:170px">303<small>don’t follow<br>you back</small></div>
<div class="n" style="left:175px;top:170px;font-size:56px;width:150px;color:#fff">1,212<small>follow each<br>other</small></div>
<div class="n" style="left:325px;top:170px">81<small>you don’t<br>follow back</small></div></div>
</body>'''
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for name, s in [('favicon-32.png', 32), ('apple-touch-icon.png', 180), ('icon-512.png', 512)]:
            pg = await br.new_page(viewport={'width': s, 'height': s}); await pg.set_content(ICON(s))
            await pg.screenshot(path=str(out/name)); await pg.close()
        pg = await br.new_page(viewport={'width': 1200, 'height': 630}); await pg.set_content(OG); await pg.wait_for_timeout(400)
        await pg.screenshot(path=str(out/'og-image.png')); await br.close()
asyncio.run(main()); print('assets ok', [x.name for x in out.iterdir()])
