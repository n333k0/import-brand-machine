"""Cositas Lindas Co. · share cards: one 1200x630 image per page (different link, different thumbnail; owner, 2026-12-02).
Renders each card in Playwright from the local server and writes media/og/<slug>.jpg. The Brisa landing and its product
page keep media/og.jpg ("viento a favor", made from _src/og.html).
Run:  python3 -m http.server 4191 (repo root), then  python3 og.py   (needs PWC = path to playwright-core)."""
import json, os, subprocess, tempfile

BASE = 'http://localhost:4191/brands/cositas-lindas-co/'
C = dict(mostaza='#F2BD1D', uva='#7B4ECB', pileta='#4C9DCC', chicle='#EA7FA8', pasto='#22A84E', mandarina='#EB7A2F',
         crema='#FFF3E0', tinta='#141114')

# slug: panel colour, text colour, badge colour, title (balanced two lines), line, photos, badge text, photo position
CARDS = {
    'home': ('mostaza', 'tinta', 'uva', 'aire lindo a<br>precio de bazar', 'Cinco cositas para el calor,<br>desde $9.900.',
             ['media/fotos/peluqueria.jpg'], 'desde<br>$9.900', '50% 30%'),
    'brisita': ('chicle', 'tinta', 'uva', 'el brisita', 'Ventilador plegable de mano<br>y de mesa. $19.900.',
                ['media/productos/brisita-beige.jpg'], 'entra en<br>la cartera', '50% 50%'),
    'cuellito': ('pileta', 'tinta', 'chicle', 'el cuellito', 'Ventilador de cuello con<br>placa fría. $29.900.',
                 ['media/productos/cuellito-hombro.jpg'], 'manos<br>libres', '50% 35%'),
    'pinzita': ('pasto', 'crema', 'mostaza', 'la pinzita', 'Ventilador con clip: al cochecito,<br>al escritorio, a la sombrilla. $29.900.',
                ['media/productos/pinzita-trio.jpg'], 'se<br>engancha', '50% 50%'),
    'llaverito': ('mandarina', 'tinta', 'uva', 'el llaverito', 'Mini ventilador con mosquetón.<br>$9.900.',
                  ['media/productos/llaverito-cuatro.jpg'], 'cuatro<br>colores', '50% 50%'),
    'manual': ('uva', 'crema', 'chicle', 'manual<br>de marca', 'Idea, logo, color, tipografía<br>y tono de Cositas Lindas Co.',
               ['media/mockups/phone.jpg'], 'v001', '50% 45%'),
    'estudio': ('pileta', 'tinta', 'mostaza', 'por qué<br>estas cinco', 'El estudio de mercado: qué traer,<br>cuánto le ganamos y Temu.',
                ['media/productos/brisita-beige.jpg', 'media/productos/cuellito-hombro.jpg', 'media/productos/llaverito-cuatro.jpg',
                 'media/fotos/color-beige.jpg', 'media/productos/pinzita-trio.jpg'], '', '50% 40%'),
    'caso': ('tinta', 'crema', 'mostaza', 'el caso<br>de marca', 'La identidad, las dos tiendas<br>y las campañas, en una página.',
             ['media/caso/m-poster.jpg'], 'v001', '50% 50%'),
}

FLOWER = ('<svg viewBox="0 0 100 100"><g fill="{c}"><circle cx="50" cy="27" r="23"/><circle cx="72" cy="43" r="23"/>'
          '<circle cx="64" cy="70" r="23"/><circle cx="36" cy="70" r="23"/><circle cx="28" cy="43" r="23"/><circle cx="50" cy="50" r="22"/></g></svg>')


def card(slug):
    bg, fg, bc, title, line, photos, badge, pos = CARDS[slug]
    if len(photos) == 1:
        ph = f'<div class="ph"><img src="{photos[0]}" style="object-position:{pos}">'
    else:  # five photos and a colour tile with the number
        tiles = ''.join(f'<i><img src="{p}"></i>' for p in photos)
        ph = f'<div class="ph grid">{tiles}<i class="n"><b>5</b></i>'
    bb = 'crema' if bc != 'mostaza' else 'tinta'
    bdg = f'<div class="bd">{FLOWER.format(c=C[bc])}<b>{badge}</b></div>' if badge else ''
    return f'''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><base href="{BASE}">
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@500;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{width:1200px;height:630px;background:{C['crema']};padding:22px;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:14px;font-family:'League Spartan',sans-serif;overflow:hidden}}
.pn{{background:{C[bg]};color:{C[fg]};border-radius:34px;padding:46px 50px;display:flex;flex-direction:column;justify-content:space-between}}
.lg{{font:800 34px/1 'League Spartan';letter-spacing:-.05em}}
h1{{margin:0;font:800 var(--h,118px)/.86 'League Spartan';letter-spacing:-.055em;text-transform:lowercase;width:max-content}}
p{{margin:0;font:500 26px/1.3 'League Spartan'}}
.ph{{border-radius:34px;overflow:hidden;position:relative;background:{C[bg]}}}
.ph>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.03)}}
.grid{{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:10px;background:none}}
.grid i{{border-radius:24px;overflow:hidden;position:relative}}.grid i img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.grid .n{{background:{C['mostaza']};display:grid;place-items:center}}.grid .n b{{font:800 120px/1 'League Spartan';letter-spacing:-.06em;color:{C['tinta']};position:relative;top:.06em}}
.bd{{position:absolute;right:24px;top:24px;width:140px;height:140px;display:grid;place-items:center;z-index:2}}
.bd svg{{position:absolute;inset:0;width:100%;height:100%}}
.bd b{{position:relative;color:{C[bb]};font:800 25px/.9 'League Spartan';letter-spacing:-.04em;text-align:center}}
</style></head><body>
<div class="pn"><div class="lg"><span style="letter-spacing:-.085em">C</span>ositas Lindas <span style="letter-spacing:-.085em">C</span>o.</div>
<h1>{title}</h1><p>{line}</p></div>
{ph}{bdg}</div>
</body></html>'''


JS = r'''
const pw = require(process.env.PWC); const cards = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
(async () => { const b = await pw.chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1200, height: 630 } })).newPage();
  for (const [slug, html] of Object.entries(cards)) {
    await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    // the title takes the biggest size that keeps its widest line inside the panel
    await p.evaluate(() => { const h = document.querySelector('h1'), pn = document.querySelector('.pn'); let s = 132;
      const room = pn.clientWidth - 100; h.style.setProperty('--h', s + 'px');
      while (s > 60 && h.offsetWidth > room) { s -= 2; h.style.setProperty('--h', s + 'px'); } });
    await p.waitForTimeout(300);
    await p.screenshot({ path: `media/og/${slug}.jpg`, type: 'jpeg', quality: 86 }); console.log('og', slug);
  }
  await b.close(); })();
'''

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs('media/og', exist_ok=True)
    d = tempfile.mkdtemp()
    open(f'{d}/cards.json', 'w').write(json.dumps({k: card(k) for k in CARDS}))
    open(f'{d}/og.js', 'w').write(JS)
    subprocess.run(['node', f'{d}/og.js', f'{d}/cards.json'], check=True)
