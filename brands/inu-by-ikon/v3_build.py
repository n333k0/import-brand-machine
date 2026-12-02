#!/usr/bin/env python3
"""INU by ikon · v3 pages builder.

Builds, from the photos in fotos-v3/ (film look, arriving in batches):
  heroes-v003.html      desktop + phone hero pairs (sky videos, splits, B&W + colour collar, POV ...)
  store-v3/index.html   + 7 store home pages (store-v3/*.html, shared store-v3/v3.css)
  feeds-v002.html       six big Instagram feed plans for ikon pivoting to INU

Run again whenever more photos land:   python3 v3_build.py
  - makes missing JPG thumbs in fotos-v3/_thumbs/ (max 1400 px) with Pillow
  - every slot lists candidate photos; the first one that exists is used, a hero/tile whose
    photos are all missing is skipped
  - sky videos videos/cielo-0*.mp4 are always referenced, with the photo as poster, so they
    start playing as soon as the files are added
Pages are static; nothing here touches the existing pages.
Screenshot check (headless Chrome paints no video posters): V3_CHECK=1 swaps videos for their posters and
writes one page per hero frame in _v3check/; V3_CHECK_TALL=1 also caps store heroes for full-page shots.
Always finish with a plain run so the published pages have the videos, then delete _v3check/.
"""
import json, os, re, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F3 = ROOT / 'fotos-v3'
NAMES = json.loads((F3 / 'names.json').read_text())
PFX = ''  # path prefix for the page being written ('' or '../')

# ───────────────────────── media ─────────────────────────

def ensure_thumb(n):
    t = F3 / '_thumbs' / f'{n}.jpg'
    if t.exists():
        return True
    src = F3 / f'{n}.png'
    if not src.exists():
        src = F3 / f'{n}.jpg'  # full-size JPG copy (the PNGs are not published)
    if not src.exists():
        return False
    try:
        from PIL import Image
        t.parent.mkdir(exist_ok=True)
        im = Image.open(src).convert('RGB')
        im.thumbnail((1400, 1400))
        tmp = t.with_suffix('.tmp.jpg')
        im.save(tmp, quality=84, optimize=True)
        os.replace(tmp, t)
        return True
    except Exception as e:  # a PNG still being written
        print('  thumb skipped', n, e)
        return False

def full(n):
    """'07' -> '07-cielo-tres-asoman'"""
    if '/' in n or '-' in n:
        return n
    for x in NAMES:
        if x.startswith(n + '-'):
            return x
    return n

def pick(*cands):
    """First available image path (root-relative), or None."""
    for c in cands:
        if c is None:
            continue
        if '/' in c:  # an older asset path
            if (ROOT / c).exists():
                return c
            continue
        n = full(c)
        if ((F3 / '_thumbs' / f'{n}.jpg').exists() or (F3 / f'{n}.png').exists() or (F3 / f'{n}.jpg').exists()) and ensure_thumb(n):
            return f'fotos-v3/_thumbs/{n}.jpg'
    return None

def P(p):
    return PFX + p

def esc(s):
    return html.escape(s, quote=True)

def poster(v):
    return f'videos/_posters/{v}.jpg'

# ───────────────────────── logos ─────────────────────────
LOGO_NAMES = {'A': 'Futura', 'B': 'Soga', 'C': 'Soga lisa', 'D': 'El collar'}

def _svg_inner(fname, viewbox):
    s = (ROOT / 'logo' / 'options-v002' / fname).read_text()
    s = re.sub(r'<\?xml.*?\?>', '', s)
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
    s = s.strip()
    inner = s[s.index('>') + 1: s.rindex('</svg>')]
    inner = inner.replace('fill="#000"', 'fill="currentColor"').replace(' color="#000"', '')
    inner = re.sub(r'\s+', ' ', inner)
    return f'<svg class="sv" viewBox="{viewbox}" aria-hidden="true">{inner}</svg>'

IKON_PATHS = re.sub(r'\s+', ' ', ''.join(re.findall(r'<path[^>]*/>', (ROOT / 'logo' / 'logo-ikon.svg').read_text())))
IKON = f'<svg class="k" viewBox="0 0 97.4 36" aria-hidden="true" fill="currentColor">{IKON_PATHS}</svg>'
LISA = _svg_inner('inu-by-ikon-v002-02-soga-lisa-line.svg', '138 138 820 156')
COLLAR = _svg_inner('inu-by-ikon-v002-03-el-collar-line.svg', '138 138 808 206')

def logo(v='A', size='1.9em', color='currentColor', tag='span', href=None, cls=''):
    st = f'font-size:{size};color:{color}'
    h = f' href="{href}"' if href else ''
    a = f'<{tag} class="lg lg{v} {cls}"{h} role="img" aria-label="INU by ikon" style="{st}">'
    if v in 'AB':
        return a + f'<span class="i">INU</span><span class="b">BY</span>{IKON}</{tag}>'
    return a + (LISA if v == 'C' else COLLAR) + f'</{tag}>'

LOGO_CSS = """
.lg{display:inline-flex;align-items:center;line-height:1;white-space:nowrap;vertical-align:middle;text-decoration:none;flex:none}
.lg .i{font-family:Futura,Jost,'League Spartan',sans-serif;font-weight:700;letter-spacing:.02em;line-height:.74;display:block}
.lgB .i{font-family:'Bagel Fat One',Poppins,sans-serif;font-weight:400;letter-spacing:.01em;line-height:.72}
.lg .b{font-family:Poppins,sans-serif;font-weight:600;font-size:.27em;letter-spacing:.14em;margin:0 .5em 0 1em;line-height:1;display:block}
.lgB .b{margin-left:.9em}
.lg .k{display:block;height:.6em;width:auto;flex:none}
.lg .sv{display:block;height:.76em;width:auto;overflow:visible}
.lgD .sv{height:1.02em;margin-bottom:-.27em}
"""

# ───────────────────────── palette ─────────────────────────
C = dict(cobalt='#07399C', butter='#FED869', tang='#FC6A21', pink='#FB2980', lilac='#CBABDC', emerald='#015F3D',
         red='#C10715', sage='#91977B', plum='#4A1332', sky='#7BB5DA', lime='#D7F264', ink='#111111', white='#FFFFFF',
         cream='#F6F1E7', sand='#E9DCC9')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1'
         '&family=Jost:wght@400;500;700;800&family=League+Spartan:wght@500;700;800;900&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

def vid(src, post, pos='50% 50%', lb=False, cls='bgi', extra=''):
    """<video> that autoplays; src may not exist yet (poster shows until it lands)."""
    c = cls + (' lb' if lb else '')
    if os.environ.get('V3_CHECK'):  # screenshot check: headless Chrome does not paint posters
        return f'<img class="{c}" src="{P(post)}" alt="" style="object-position:{pos}{extra}">'
    return (f'<video class="{c}" src="{P(src)}" poster="{P(post)}" autoplay muted loop playsinline preload="metadata" '
            f'style="object-position:{pos}{extra}" aria-hidden="true"></video>')

def img(src, pos='50% 50%', cls='bgi', alt=''):
    return f'<img class="{cls}" src="{P(src)}" alt="{esc(alt)}" style="object-position:{pos}" loading="lazy">'

# ═════════════════════════ HEROES ═════════════════════════
HERO_CSS = """
:root{--bg:#F3F3F5;--g:clamp(16px,5vw,112px)}*{box-sizing:border-box}
html{font-size:clamp(15px,.36vw + 12.4px,22px)}body{margin:0;background:var(--bg);color:#111;font-family:Poppins,sans-serif;line-height:1.55;overflow-x:clip}
a{color:inherit}header.top{padding:clamp(2.5rem,6vw,6rem) var(--g) 2rem}
h1.t{font-family:Futura,Jost,sans-serif;font-weight:700;font-size:clamp(2.6rem,8vw,7.5rem);line-height:.92;letter-spacing:-.03em;margin:0 0 1.2rem;text-transform:lowercase}
h1.t em{font-family:"Instrument Serif",serif;font-weight:400}
h2{font-family:Futura,Jost,sans-serif;font-size:clamp(1.5rem,3vw,2.6rem);letter-spacing:-.02em;line-height:1;margin:.2rem 0 .4rem}
.k2{font-weight:700;letter-spacing:.14em;font-size:.78rem}.mut{color:#5b5b63;font-size:.88rem;margin:0}
.lead{font-size:clamp(1.05rem,1.6vw,1.35rem);max-width:46em}
.legend{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem;margin-top:2rem;max-width:72rem}
.legend div{background:#fff;border-radius:1rem;padding:1.4rem 1.2rem 1rem;display:flex;flex-direction:column;gap:1rem;align-items:flex-start;min-width:0}
.legend small{font-size:.74rem;color:#5b5b63}.legend b{font-size:.82rem}
@media (max-width:860px){.legend{grid-template-columns:repeat(2,minmax(0,1fr))}}
.chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:.5rem 0 0}.chips span{font-size:.7rem;font-weight:600;border:1px solid #111;border-radius:99px;padding:.2em .8em;letter-spacing:.04em}
.chips span.v{background:#111;color:#fff}
.hr{padding:clamp(1.8rem,3.5vw,3.5rem) var(--g);overflow:hidden}.hr:nth-child(even){background:#fff}
.pair{display:grid;gap:clamp(1rem,3vw,3rem);grid-template-columns:minmax(0,1fr);align-items:end;margin-top:1.2rem}
@media (min-width:860px){.pair{grid-template-columns:minmax(0,1fr) 14rem}}
.bw{background:#111;border-radius:1rem;padding:0 .5rem .5rem;min-width:0}
.chrome{display:flex;align-items:center;gap:.4rem;padding:.6rem .3rem;color:#aaa;font-size:.72rem}.chrome i{width:.6rem;height:.6rem;border-radius:50%;background:#555}.chrome span{margin-left:.6rem}
.phone{background:#111;border-radius:2rem;padding:.5rem;max-width:14rem;width:100%;justify-self:center}.phone .vp{border-radius:1.6rem}
.vp{position:relative;overflow:hidden;width:100%}.stage{position:absolute;left:0;top:0;transform-origin:0 0;container-type:inline-size}
/* hero stage */
.hx{position:absolute;inset:0;overflow:hidden;container-type:size;font-family:Poppins,sans-serif;font-size:clamp(10px,1.08cqw,16px);line-height:1.4}
.hx .bgi{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hx video.lb{transform:scale(1.09)}
.hx .fu{font-family:Futura,"Jost",sans-serif;font-weight:700;letter-spacing:-.03em}
.hx .lo{text-transform:lowercase}
.hx .fx{font-family:Anton,"League Spartan",sans-serif;font-weight:400;text-transform:uppercase;line-height:.9;letter-spacing:.005em}
.hx .se{font-family:"Instrument Serif",serif;font-style:italic;font-weight:400;letter-spacing:0}
.hx .ba{font-family:"Bagel Fat One",Poppins,sans-serif;font-weight:400;line-height:.95}
.hx h1{margin:0 0 .35em;font-size:min(6.6cqw,12cqh);line-height:.92}
.hx h1.big{font-size:min(7.4cqw,13cqh)}.hx h1.xl{font-size:min(8.6cqw,15cqh)}.hx h1.fx{font-size:min(8.4cqw,15cqh)}
.hx .kk{margin:0 0 1em;font-weight:700;font-size:.8em;letter-spacing:.16em;text-transform:uppercase}
.hx .sb{margin:0 0 1.4em;font-size:1.12em;max-width:26em}
.hn{position:absolute;left:0;right:0;top:0;z-index:5;display:flex;align-items:center;gap:2.4em;padding:1.8em 3.4em}
.hn .hl{display:flex;gap:2em;font-weight:600;font-size:.95em}.hn .cart{margin-left:auto;font-weight:600;font-size:.95em}
.hn .burger{display:none;margin-left:auto;flex-direction:column;gap:.35em}.hn .burger i{display:block;width:1.9em;height:.2em;background:currentColor;border-radius:1em}
.sp~.hn .cart,.fr2~.hn .cart{background:#fff;color:#111;padding:.55em 1.1em;border-radius:99em}
.sbar{display:none}
.hb{display:inline-block;padding:1em 1.8em;border-radius:99em;font-weight:700;font-size:1em;text-decoration:none;white-space:nowrap}
.sc{position:absolute;inset:0;background:rgba(0,0,0,.16);z-index:1}
.sc.flat{background:rgba(0,0,0,.2)}
.ht{position:absolute;z-index:3;color:#fff;max-width:80%}
.ht.tl{left:3.4em;top:8em}.ht.bl{left:3.4em;bottom:max(8em,130px)}.ht.br{right:3.4em;bottom:max(8em,130px);text-align:right;display:flex;flex-direction:column;align-items:flex-end}
.ht.cc{left:0;right:0;max-width:none;top:50%;transform:translateY(-46%);text-align:center}
.ht.cc h1{font-size:min(10cqw,17cqh)}.ht.cc .sb{margin-inline:auto}
/* split */
.sp{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr}
.sp.w{grid-template-columns:1fr 1.25fr}
.sp.rv .pl{order:2}
.sp .pl{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:7em 3.4em 9em;min-height:0;position:relative}
.sp .pp{position:relative;overflow:hidden}
/* framed photo on a full colour plate */
.fr2{position:absolute;inset:0}
.fr2 .pl{position:absolute;left:3.4em;top:0;bottom:0;width:50%;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:7em 0 9em}
.fr2 .fp{position:absolute;right:3.4em;top:6.4em;bottom:3.4em;width:40%;border-radius:1.4em;overflow:hidden}
/* B&W with colour collar: giant condensed word */
.bn{position:absolute;left:3.4em;right:3.4em;bottom:max(7em,112px);z-index:3;display:flex;align-items:flex-end;justify-content:space-between;gap:2em}
.bn h1.fx{font-size:min(19cqw,36cqh);line-height:.82;margin:0;white-space:nowrap}
.bn.long h1.fx{font-size:min(12cqw,24cqh)}.bn .bnr{color:#fff;max-width:22em;padding-bottom:.4em}.bn .bnr .sb{margin-bottom:1.2em}
/* ticker */
.mq{position:absolute;left:0;right:0;bottom:0;z-index:4;overflow:hidden;white-space:nowrap;font-family:Anton,sans-serif;font-size:1.5em;letter-spacing:.04em;padding:.55em 0;text-transform:uppercase}
.mq div{display:inline-flex;animation:mq 38s linear infinite}.mq span{padding-right:1.2em}
@keyframes mq{to{transform:translateX(-50%)}}
/* stamp */
.stamp{position:absolute;z-index:4;width:11em;aspect-ratio:1}
.stamp svg{width:100%;height:100%;display:block;overflow:visible}
.stamp .ring{transform-origin:100px 100px;animation:spin 22s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.stamp text{font-family:Poppins,sans-serif;font-weight:700;font-size:15.5px;letter-spacing:3.1px;text-transform:uppercase}
.stamp .mid{font-family:'Bagel Fat One',sans-serif;font-size:34px;letter-spacing:0;text-transform:none}
/* price sticker */
.pr{position:absolute;z-index:3;left:8%;bottom:12%;width:10em;aspect-ratio:1;border-radius:50%;background:#FED869;color:#111;display:grid;place-content:center;text-align:center;font-family:"Bagel Fat One",sans-serif;font-size:min(1.6cqw,2.6cqh);transform:rotate(-10deg)}
.pr small{display:block;font-family:Poppins,sans-serif;font-weight:600;font-size:.42em;letter-spacing:.06em;text-transform:uppercase}
/* small label */
.lbl{position:absolute;z-index:4;font-weight:700;font-size:.78em;letter-spacing:.14em;text-transform:uppercase;padding:.5em 1em;border-radius:99em}
.cam{position:absolute;inset:6.6em 2.4em 2.4em;z-index:2;pointer-events:none;border:0}
.cam i{position:absolute;width:2.4em;height:2.4em;border:.22em solid #fff}
.cam i:nth-child(1){left:0;top:0;border-right:0;border-bottom:0}.cam i:nth-child(2){right:0;top:0;border-left:0;border-bottom:0}
.cam i:nth-child(3){left:0;bottom:0;border-right:0;border-top:0}.cam i:nth-child(4){right:0;bottom:0;border-left:0;border-top:0}
/* sticker collage */
.col{position:absolute;inset:0}
.stk{position:absolute;aspect-ratio:1;border-radius:50%;object-fit:cover;border:.5em solid #fff;z-index:2}
.s1{width:22cqw;left:4%;top:14%;transform:rotate(-8deg)}.s2{width:17cqw;left:22%;bottom:5%;transform:rotate(6deg)}
.s3{width:16cqw;right:5%;top:12%;transform:rotate(9deg)}.s4{width:19cqw;right:19%;bottom:4%;transform:rotate(-5deg)}.s5{width:13cqw;right:3%;bottom:34%;transform:rotate(-12deg)}
.col .ct{position:absolute;left:50%;top:45%;transform:translate(-50%,-50%);text-align:center;z-index:3;width:42%}
.col .ct h1{font-size:min(7cqw,12cqh)}.col .ct .sb{margin-inline:auto}
/* triptych of stories */
.tri{position:absolute;left:0;right:0;top:0;bottom:30%;display:grid;grid-template-columns:repeat(3,1fr)}
.tc{position:relative;overflow:hidden}
.band{position:absolute;left:0;right:0;bottom:0;height:30%;display:flex;align-items:flex-start;justify-content:space-between;gap:2em;padding:2.2em 3.4em}
.band h1{font-size:min(4.6cqw,8cqh);margin:0}
/* people mosaic */
.mos{position:absolute;inset:0;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:.6em;padding:6.4em 1.2em 1.2em}
.mi{width:100%;height:100%;object-fit:cover;border-radius:1em;min-height:0;min-width:0}
.mos .mi:nth-child(1){grid-area:1/1}.mos .mi:nth-child(2){grid-area:2/1}.mos .mi:nth-child(3){grid-area:1/4}.mos .mi:nth-child(4){grid-area:2/4}.mos .mi:nth-child(5){grid-area:2/2}.mos .mi:nth-child(6){grid-area:2/3}
.mc{grid-area:1/2/2/4;border-radius:1em;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:2em 2.6em}
.mc h1{font-size:min(5.2cqw,8.6cqh)}.mc .sb{margin-bottom:1em}
/* ── phone (container under 700px wide) ── */
@container (max-width:700px){
 .hx{font-size:14px}
 .sbar{display:flex;position:absolute;left:0;right:0;top:0;z-index:6;height:3.1em;align-items:center;justify-content:space-between;padding:.2em 2em 0 2.3em;font-weight:700;font-size:1.02em}
 .sbar span{display:flex;gap:.45em;align-items:center}
 .sbar .sg{display:block;width:1.15em;height:.75em;background:linear-gradient(90deg,currentColor 0 18%,transparent 18% 27%,currentColor 27% 45%,transparent 45% 54%,currentColor 54% 72%,transparent 72% 81%,currentColor 81%);clip-path:polygon(0 100%,100% 0,100% 100%)}
 .sbar .bt{display:block;width:1.6em;height:.78em;border:.12em solid currentColor;border-radius:.25em;position:relative}
 .sbar .bt::after{content:"";position:absolute;inset:.1em;right:.35em;background:currentColor;border-radius:.1em}
 .sp~.sbar,.fr2~.sbar{color:var(--pc)!important}
 .hn{padding:5.4em 2.8em 1em}.hn .hl,.hn .cart{display:none}.hn .burger{display:flex}
 .hx h1{font-size:min(12.5cqw,7.2cqh)}.hx h1.big{font-size:min(13cqw,7.6cqh)}.hx h1.xl{font-size:min(14cqw,8cqh)}.hx h1.fx{font-size:min(15cqw,8.6cqh)}
 .hx .sb{font-size:1em}
 .sp~.hn,.fr2~.hn{color:var(--pc)!important}
 .ht.tl{left:1.6em;top:9.4em;max-width:90%}.ht.bl,.ht.br{left:1.4em;right:1.4em;max-width:none;bottom:max(8em,120px);text-align:left;align-items:flex-start}
 .ht.cc h1{font-size:min(15cqw,9cqh)}
 .sp,.sp.w{grid-template-columns:1fr;grid-template-rows:auto minmax(0,1fr)}.sp .pl,.sp.rv .pl{order:0;padding:9.2em 1.6em 1.6em}.sp .pp{order:1}
 .fr2 .pl{left:1.6em;right:1.6em;width:auto;top:9.2em;bottom:auto;padding:0;justify-content:flex-start}
 .fr2 .fp{left:1.4em;right:1.4em;width:auto;top:auto;height:41%;bottom:1.4em}
 .bn{left:1.4em;right:1.4em;flex-direction:column;align-items:flex-start;gap:1em;bottom:max(7em,104px)}
 .bn h1.fx{font-size:min(27cqw,15cqh);white-space:normal}.bn.long h1.fx{font-size:min(18cqw,10cqh)}
 .mq{font-size:1.15em}
 .stamp{width:8.4em}
 .cam{inset:8.4em 1.2em 1.2em}
 .s1{width:40cqw;left:-4%;top:12%}.s2{width:34cqw;left:4%;bottom:4%}.s3{width:30cqw;right:-3%;top:13%}.s4{width:36cqw;right:2%;bottom:3%}.s5{display:none}
 .col .ct{width:88%;top:50%}.col .ct h1{font-size:min(14cqw,7.6cqh)}
 .tri{bottom:44%;top:6.6em}.band{height:44%;flex-direction:column;justify-content:flex-start;gap:1.2em;padding:1.6em 1.4em 8em}.band h1{font-size:min(10cqw,5.4cqh)}
 .pr{width:7.5em;font-size:min(5cqw,2.6cqh);left:auto;right:6%;bottom:8%}
 .mos{grid-template-columns:1fr 1fr;grid-template-rows:auto 1fr 1fr;padding:6.8em .8em .8em}
 .mc{grid-area:1/1/2/3;padding:1.4em}.mc h1{font-size:min(10cqw,6cqh)}
 .mos .mi:nth-child(1){grid-area:2/1}.mos .mi:nth-child(2){grid-area:2/2}.mos .mi:nth-child(3){grid-area:3/1}.mos .mi:nth-child(4){grid-area:3/2}.mos .mi:nth-child(5),.mos .mi:nth-child(6){display:none}
 .hide-ph{display:none}
}
"""

LINKS = '<a>Correas</a><a>Collares</a><a>Arneses</a><a>Camas</a><a>Cuidado</a><a>Kits</a>'
_uid = [0]

def nav(lv, color, pc=None):
    pc = pc or color
    return (f'<nav class="hn" style="color:{color};--pc:{pc}">{logo(lv, "1.9em")}<span class="hl">{LINKS}</span>'
            f'<span class="cart">Carrito (0)</span><span class="burger"><i></i><i></i></span></nav>'
            f'<div class="sbar" style="color:{color};--pc:{pc}"><b>9:41</b><span><i class="sg"></i><i class="bt"></i></span></div>')

def txt(h):
    """kicker + h1 + sub + cta block"""
    kk = f'<p class="kk">{h["kk"]}</p>' if h.get('kk') else ''
    sb = f'<p class="sb">{h["sb"]}</p>' if h.get('sb') else ''
    cb, ct = h.get('cta_c', (C['white'], C['ink']))
    return f'{kk}<h1 class="{h.get("hc", "fu lo")}">{h["h1"]}</h1>{sb}<a class="hb" style="background:{cb};color:{ct}">{h["cta"]}</a>'

def stamp(text, mid, bg, fg, pos):
    _uid[0] += 1
    i = f'c{_uid[0]}'
    return (f'<div class="stamp" style="{pos};color:{fg}"><svg viewBox="0 0 200 200" aria-hidden="true">'
            f'<circle cx="100" cy="100" r="98" fill="{bg}"/><g class="ring"><defs><path id="{i}" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>'
            f'<text fill="currentColor"><textPath href="#{i}">{text}</textPath></text></g>'
            f'<text class="mid" x="100" y="112" text-anchor="middle" fill="currentColor">{mid}</text></svg></div>')

def ticker(text, bg, fg):
    t = f'<span>{text}</span>' * 4
    return f'<div class="mq" style="background:{bg};color:{fg}"><div>{t}{t}</div></div>'

def media(h):
    m = h['m']
    if m[0] == 'v':
        return vid(m[1], m[2], m[3] if len(m) > 3 else '50% 50%', lb=m[4] if len(m) > 4 else False)
    return img(m[1], m[2] if len(m) > 2 else '50% 50%')

def hero_body(h):
    L = h['L']; ex = h.get('ex', '')
    if L == 'full':
        sc = '<div class="sc"></div>' if h.get('sc', True) else ''
        return media(h) + sc + f'<div class="ht {h.get("pos", "bl")}">{txt(h)}</div>' + ex
    if L == 'split':
        bg, fg = h['pl']
        return (f'<div class="sp {h.get("sv", "")}"><div class="pl" style="background:{bg};color:{fg}">{txt(h)}</div>'
                f'<div class="pp">{media(h)}{h.get("pex", "")}</div></div>' + ex)
    if L == 'frame':
        bg, fg = h['pl']
        return (f'<div class="fr2" style="background:{bg}"><div class="pl" style="color:{fg}">{txt(h)}</div>'
                f'<div class="fp">{media(h)}{h.get("pex", "")}</div></div>' + ex)
    if L == 'byn':
        cb, ct = h.get('cta_c', (C['white'], C['ink']))
        sb = f'<p class="sb">{h["sb"]}</p>' if h.get('sb') else ''
        return (media(h) + '<div class="sc"></div>' +
                f'<div class="bn {h.get("bl", "")}"><h1 class="fx" style="color:{h["wc"]}">{h["h1"]}</h1><div class="bnr">{sb}'
                f'<a class="hb" style="background:{cb};color:{ct}">{h["cta"]}</a></div></div>' + ex)
    if L == 'mos':
        bg, fg = h['pl']
        ims = ''.join(img(p, cls='mi') for p in h['ims'])
        return f'<div class="mos">{ims}<div class="mc" style="background:{bg};color:{fg}">{txt(h)}</div></div>' + ex
    if L == 'tri':
        bg, fg = h['pl']
        cols = ''.join(f'<div class="tc">{img(p, "50% 40%")}</div>' for p in h['ims'])
        cb, ct = h.get('cta_c', (C['white'], C['ink']))
        return (f'<div class="tri">{cols}</div><div class="band" style="background:{bg};color:{fg}"><h1 class="{h.get("hc", "fu lo")}">{h["h1"]}</h1>'
                f'<div><p class="sb">{h.get("sb", "")}</p><a class="hb" style="background:{cb};color:{ct}">{h["cta"]}</a></div></div>' + ex)
    if L == 'col':
        stk = ''.join(f'<img class="stk s{i + 1}" src="{P(p)}" alt="" loading="lazy">' for i, p in enumerate(h['ims'][:5]))
        return f'<div class="col">{stk}<div class="ct" style="color:{h["fg"]}">{txt(h)}</div></div>' + ex
    raise ValueError(L)

def frame(h, w, hh):
    bg = h.get('bg', '#111')
    navc = h.get('nav', '#fff')
    return (f'<div class="vp" data-w="{w}" data-h="{hh}"><div class="stage"><div class="hx" style="background:{bg}">'
            f'{hero_body(h)}{nav(h["lv"], navc, h.get("navp"))}</div></div></div>')

def heroes():
    W = C['white']; K = C['ink']
    H = []
    def add(**k):
        H.append(k)
    # ── animated sky videos ──
    p = pick('01')
    if p: add(t='Borzoi en el cielo', d='Video a sangre: el cielo se mueve, el titular blanco queda quieto abajo a la izquierda.', lv='C',
              v=1, L='full', m=('v', 'videos/cielo-01-borzoi.mp4', p, '50% 40%'), bg='#5d86c4',
              kk='correa de soga · 10 colores', h1='el cielo<br><span class="se">también se pasea.</span>', hc='fu lo xl',
              sb='Correa trenzada de soga de escalada. $54.000 o 6 × $9.000.', cta='Ver correas')
    p = pick('02')
    if p: add(t='Salchicha arriba', d='Split de dos colores: placa manteca contra el cielo celeste del video. Titular Bagel, una sola acción.', lv='B',
              v=1, L='split', m=('v', 'videos/cielo-02-salchicha.mp4', p, '58% 40%'), pl=(C['butter'], K), nav=K, navp=K, bg=C['butter'],
              kk='collar trenzado · naranja', h1='arriba,<br>salchicha.', hc='ba big', sb='Collar de soga con chapita de metal. $24.000 o 6 × $4.000.',
              cta='Comprar collar', cta_c=(C['cobalt'], W))
    p = pick('07')
    if p: add(t='Tres asoman', d='Video a sangre con tres perros que se asoman a la cámara; titular centrado gigante y sello giratorio.', lv='D',
              v=1, L='full', m=('v', 'videos/cielo-03-tres-asoman.mp4', p, '50% 35%'), pos='bl', bg='#6f9bd6',
              kk='tres collares, un paseo', h1='¿quién<br>sale hoy?', hc='ba xl', sb='Pug rosa, corgi azul, jack naranja. Elegí el tuyo.',
              cta='Elegir color', cta_c=(C['butter'], K),
              ex=stamp('soga de escalada · hecho en buenos aires · ', '$24k', C['pink'], W, 'right:5%;top:20%'))
    p = pick('08')
    if p: add(t='Shiba y el avión', d='Video a sangre con ticker de envíos y cuotas abajo; el texto va arriba para dejar volar al shiba.', lv='A',
              v=1, L='full', m=('v', 'videos/cielo-04-shiba-avion.mp4', p, '50% 45%'), pos='tl', bg='#6f9bd6',
              kk='correa larga · 1,8 m', h1='despegá<br><span class="se">el paseo.</span>', hc='fu lo xl', sb='Soga de escalada, mosquetón de aluminio, diez colores.',
              cta='Ver la correa', ex=ticker('Envíos a todo el país · 6 cuotas sin interés · Soga de escalada · Hecho en Buenos Aires · ', C['butter'], K))
    p = pick('14')
    if p: add(t='Samoyedo en las nubes', d='Split invertido: placa mandarina, video 3:4 del samoyedo con cielo celeste. Nada se repite de color.', lv='C',
              v=1, L='split', sv='rv', m=('v', 'videos/cielo-05-samoyedo.mp4', p, '50% 35%', True), pl=(C['tang'], K), nav=W, navp=K, bg=C['tang'],
              kk='collar cobalto · talle XL', h1='nube<br><span class="se">con collar.</span>', hc='fu lo big', sb='El cobalto se ve desde el piso. $24.000 o 6 × $4.000.',
              cta='Ver collares', cta_c=(K, W))
    add(t='Nudo en el cielo', d='Animación sobre fondo azul con placa manteca; la rosquilla de soga es el producto.', lv='B',
        v=1, L='split', m=('v', 'videos/anim-21-cielo-nudo.mp4', poster('anim-21-cielo-nudo'), '50% 40%', True), pl=(C['butter'], K), nav=K, navp=K, bg=C['butter'],
        kk='juguete de soga', h1='sostené<br>el nudo.', hc='ba big', sb='Nudo de soga de escalada para morder sin culpa. $9.500.',
        cta='Sumar juguete', cta_c=(C['cobalt'], W))
    add(t='Dálmata en el aire', d='Placa lima contra el fondo cobalto del video, con sello giratorio de cuotas.', lv='D',
        v=1, L='split', sv='rv', m=('v', 'videos/anim-08-dalmatian-jump.mp4', poster('anim-08-dalmatian-jump'), '50% 40%', True), pl=(C['lime'], K), nav=W, navp=K, bg=C['lime'],
        kk='correa + collar · el kit', h1='saltá<br>la cuadra.', hc='ba big', sb='Kit correa y collar en caja. $74.900 o 6 × $12.483.',
        cta='Llevar el kit', cta_c=(K, W),
        pex=stamp('6 cuotas sin interés · 6 cuotas sin interés · ', '6×', C['butter'], K, 'left:6%;bottom:14%'))
    add(t='Salchicha a toda velocidad', d='Animación sobre celeste con placa rosa: el arnés se ve en movimiento.', lv='A',
        v=1, L='split', m=('v', 'videos/anim-20-salchicha-corre.mp4', poster('anim-20-salchicha-corre'), '45% 50%', True), pl=(C['pink'], W), nav=W, navp=W, bg=C['pink'],
        kk='arnés de soga', h1='corre,<br><span class="se">no se escapa.</span>', hc='fu lo big', sb='Arnés trenzado que no roza. $42.000 o 6 × $7.000.',
        cta='Ver arneses', cta_c=(W, K))
    add(t='Plastilina', d='Stop motion sobre manteca con placa cobalto. El chiste del titular lo hace el video.', lv='B',
        v=1, L='split', sv='rv', m=('v', 'videos/anim-30-plastilina.mp4', poster('anim-30-plastilina'), '50% 50%', True), pl=(C['cobalt'], W), nav=K, navp=W, bg=C['cobalt'],
        kk='hecho a mano', h1='hecho a mano,<br><span class="se">ponele.</span>', hc='fu lo big', sb='La soga sí la trenzamos a mano, en Buenos Aires.',
        cta='Conocer el taller', cta_c=(C['butter'], K))
    add(t='Pasarela', d='Video oscuro a sangre con titular condensado blanco; la temporada como en un desfile.', lv='C',
        v=1, L='full', m=('v', 'videos/anim-32-pasarela.mp4', poster('anim-32-pasarela'), '50% 30%', True), bg='#111',
        kk='temporada verano', h1='temporada<br>soga.', hc='fx', sb='Diez colores nuevos, uno por barrio.', cta='Ver la colección')
    add(t='Flash en el pasto', d='Video nocturno con flash, titular arriba y etiqueta tipo cámara.', lv='D',
        v=1, L='full', m=('v', 'videos/anim-23-flash-pasto.mp4', poster('anim-23-flash-pasto'), '50% 40%', True), pos='tl', bg='#0e1a3a',
        kk='paseo de las 23', h1='de noche<br><span class="se">también.</span>', hc='fu lo xl', sb='Soga con hilo reflectivo. Se ve con cualquier flash.',
        cta='Ver reflectivas', cta_c=(C['pink'], W), ex='<span class="lbl" style="right:3.4em;bottom:max(8em,130px);background:#fff;color:#111">● flash on</span>')
    add(t='Diorama porteño', d='Maqueta animada de Buenos Aires con placa ciruela; split de dos colores bien distintos.', lv='A',
        v=1, L='split', m=('v', 'videos/anim-31-diorama.mp4', poster('anim-31-diorama'), '50% 50%', True), pl=(C['plum'], W), nav=W, navp=W, bg=C['plum'],
        kk='diez barrios, diez colores', h1='Buenos Aires<br><span class="se">en miniatura.</span>', hc='fu big', sb='Cada color lleva el nombre de un barrio. ¿Cuál es el tuyo?',
        cta='Buscar mi barrio', cta_c=(C['lime'], K))
    # ── new photos ──
    p = pick('50', '51', '06')
    if p: add(t='Horizonte con correa', d='Foto de cielo 16:9 a sangre, titular blanco gigante abajo, nada más.', lv='B',
              L='full', m=('i', p, '50% 45%'), bg='#6f8fb5', kk='correa larga · 1,8 m', h1='horizonte<br>con correa.', hc='ba xl',
              sb='Para los que caminan hasta que se termina la costanera.', cta='Ver correas')
    p = pick('59')
    if p: add(t='Blanco y negro · rojo', d='Foto en blanco y negro donde solo el collar tiene color; la palabra gigante toma ese color.', lv='A',
              L='byn', m=('i', p, '50% 78%'), bg='#222', wc='#E41614', h1='ROJO.', sb='Collar trenzado rojo La Boca. $24.000 o 6 × $4.000.',
              cta='Comprar rojo', cta_c=('#E41614', W))
    p = pick('60')
    if p: add(t='Blanco y negro · cobalto', d='Split: placa cobalto contra la foto en blanco y negro; el collar es el único azul.', lv='D',
              L='split', m=('i', p, '50% 40%'), pl=(C['cobalt'], W), nav=W, navp=W, bg=C['cobalt'],
              kk='un solo color', h1='UN SOLO<br>COLOR.', hc='fx', sb='Todo lo demás es gris. El collar no. $24.000.',
              cta='Ver cobalto', cta_c=(W, K))
    p = pick('61')
    if p: add(t='Blanco y negro · dos perros', d='Blanco y negro con palabra condensada en el color del collar, a todo el ancho.', lv='C',
              L='byn', bl='long', m=('i', p, '50% 75%'), bg='#222', wc=C['lime'], h1='EL COLOR<br>LO PONE ÉL.', sb='Pug y galgo, collares de soga. Desde $24.000.',
              cta='Elegir color', cta_c=(C['lime'], K))
    p = pick('62')
    if p: add(t='Blanco y negro · naranja', d='Placa mandarina, foto en blanco y negro con collar naranja. Titular condensado.', lv='B',
              L='split', sv='rv', m=('i', p, '50% 40%'), pl=(C['tang'], K), nav=W, navp=K, bg=C['tang'],
              kk='collar · mandarina', h1='NARANJA<br>MECÁNICA.', hc='fx', sb='Bulldog serio, collar alegre. $24.000 o 6 × $4.000.',
              cta='Comprar naranja', cta_c=(K, W))
    p = pick('63', '64', '65')
    if p: add(t='Desde la correa · vereda', d='Punto de vista del dueño: la mano, la correa y el perro adelante. Titular arriba, a sangre.', lv='A',
              L='full', m=('i', p, '50% 60%'), pos='tl', bg='#555',
              kk='desde la correa', h1='esta vista<br><span class="se">es tuya.</span>', hc='fu lo xl', sb='Dos metros de soga y el barrio entero adelante.',
              cta='Ver correas', cta_c=(C['butter'], K))
    p = pick('64', '63')
    if p: add(t='Desde la correa · loma', d='Video POV animado: la mano, la soga azul y el perro subiendo la loma. Placa rosa contra cielo y pasto.', lv='B',
              v=1, L='split', sv='w', m=('v', 'videos/cielo-06-pov-loma.mp4', p, '50% 55%', True), pl=(C['pink'], W), nav=W, navp=W, bg=C['pink'],
              kk='cielo animado · desde la correa', h1='subí<br>la loma.', hc='ba big', sb='Correa larga de 1,8 m, agarre acolchado. $54.000 o 6 × $9.000.',
              cta='Comprar correa', cta_c=(C['butter'], K))
    p = pick('65', '64', '63')
    if p: add(t='Desde la correa · enmarcado', d='La foto POV enmarcada sobre placa lila, titular Bagel a la izquierda.', lv='C',
              L='frame', m=('i', p, '50% 55%'), pl=(C['lilac'], K), nav=K, navp=K, bg=C['lilac'],
              kk='desde la correa · 02', h1='vos<br>sostenés,<br>él guía.', hc='ba big', sb='Correa de soga con agarre acolchado. $54.000.',
              cta='Comprar correa', cta_c=(K, W))
    ims = [x for x in (pick('17'), pick('18'), pick('20'), pick('21'), pick('24'), pick('26')) if x]
    if len(ims) == 6: add(t='Gente que hace · mosaico', d='Seis talleres de Buenos Aires con sus perros alrededor de una placa ciruela.', lv='B',
                          L='mos', ims=ims, pl=(C['plum'], W), nav=K, navp=K, bg=C['cream'],
                          kk='gente que hace', h1='oficio,<br><span class="se">con perro abajo.</span>', hc='fu lo',
                          sb='Ceramistas, ilustradoras, DJs, florerías. Y sus perros.', cta='Ver la serie', cta_c=(C['butter'], K))
    p = pick('22', '25')
    if p: add(t='Gente que hace · arquitecta', d='Split: placa mandarina contra un taller blanco con maquetas. Dos colores muy distintos.', lv='D',
              L='split', m=('i', p, '50% 45%'), pl=(C['tang'], K), nav=K, navp=K, bg=C['tang'],
              kk='gente que hace · 05', h1='a escala<br><span class="se">1:1.</span>', hc='fu lo xl', sb='El collar lima lo eligió el dálmata. La maqueta, ella.',
              cta='Ver collar lima', cta_c=(K, W))
    p = pick('57', '58', '56')
    if p: add(t='Chapita de metal', d='Producto en macro con la chapita grabada y precio en sticker redondo. Placa manteca.', lv='B',
              L='split', sv='rv', m=('i', p, '50% 50%'), pl=(C['butter'], K), nav=W, navp=K, bg=C['butter'],
              kk='chapita de metal · grabado gratis', h1='con nombre<br>y apellido.', hc='ba big', sb='Grabamos el nombre y tu teléfono. Llega en 48 h.',
              cta='Grabar chapita', cta_c=(C['cobalt'], W),
              pex='<div class="pr" style="background:#07399C;color:#fff">$15.000<small>con grabado</small></div>')
    p = pick('29')
    if p: add(t='Pared roja', d='Foto contra pared roja enmarcada sobre placa cobalto: rojo y azul, nunca rojo con rojo.', lv='A',
              L='frame', m=('i', p, '50% 50%'), pl=(C['cobalt'], W), nav=W, navp=W, bg=C['cobalt'],
              kk='barrio en color · San Telmo', h1='la vereda<br><span class="se">es pasarela.</span>', hc='fu lo big', sb='Correa rosa chicle, perro negro, pared roja. Funciona.',
              cta='Ver rosa', cta_c=(C['pink'], W))
    p = pick('31')
    if p: add(t='Azulejos', d='Split: placa mandarina contra azulejos azules; el collar amarillo hace de tercer color.', lv='C',
              L='split', m=('i', p, '50% 55%'), pl=(C['tang'], K), nav=K, navp=K, bg=C['tang'],
              kk='barrio en color · Boedo', h1='salchicha<br><span class="se">de azulejo.</span>', hc='fu lo big', sb='Collar manteca, talle S. $24.000 o 6 × $4.000.',
              cta='Comprar manteca', cta_c=(C['cobalt'], W))
    p = pick('30', '33', '34')
    if p: add(t='Portón verde', d='Portón verde salvia enmarcado sobre placa rosa. Titular Bagel blanco.', lv='D',
              L='frame', m=('i', p, '50% 50%'), pl=(C['pink'], W), nav=W, navp=W, bg=C['pink'],
              kk='barrio en color · Palermo', h1='verde<br>que te<br>quiero.', hc='ba big', sb='Correa mandarina contra portón verde. Elegí al revés si querés.',
              cta='Ver mandarina', cta_c=(W, K))
    p = pick('37', '41', '38')
    if p: add(t='Foto flash', d='Foto de celular con flash a sangre, marcas de cámara y titular arriba.', lv='B',
              L='full', m=('i', p, '50% 45%'), pos='tl', bg='#222',
              kk='foto de celular', h1='sacale<br><span class="se">una foto.</span>', hc='fu lo xl', sb='Etiquetá @ikonlamps y salís en la tienda.',
              cta='Subir mi foto', cta_c=(C['butter'], K), ex='<div class="cam"><i></i><i></i><i></i><i></i></div>')
    ims = [x for x in (pick('47'), pick('48'), pick('49')) if x]
    if len(ims) < 3:
        ims = [x for x in (pick('09'), pick('10'), pick('11')) if x]
    if len(ims) == 3: add(t='Tres stories de cielo', d='Tres fotos verticales como stories y una banda cobalto con el titular.', lv='A',
                          L='tri', ims=ims, pl=(C['cobalt'], W), nav=W, bg=C['cobalt'],
                          h1='mirá<br><span class="se">para arriba.</span>', hc='fu lo', sb='Ocho perros, ocho cielos, un solo color de soga por día.',
                          cta='Ver la serie', cta_c=(C['butter'], K))
    ims = [x for x in (pick('73'), pick('75'), pick('78'), pick('77'), pick('72')) if x]
    if len(ims) < 5:
        ims = [x for x in (pick('53'), pick('54'), pick('55'), pick('44'), pick('46'), pick('45')) if x][:5] if len(ims) < 5 else ims
    if len(ims) == 5: add(t='Kit de marca en stickers', d='Collage de stickers: lata, papelería, pins y stickers del kit, con sello giratorio.', lv='D',
                          L='col', ims=ims, fg=K, nav=K, bg=C['butter'],
                          kk='regalos y kit de marca', h1='todo<br>con sello.', hc='ba', sb='Caja, papel de seda, stickers y lata de galletitas.',
                          cta='Armar regalo', cta_c=(C['red'], W),
                          ex=stamp('regalo listo · no hace falta envolver · ', 'INU', C['cobalt'], W, 'left:39%;bottom:8%'))
    p = pick('45', '44', '46')
    if p: add(t='Nudo en macro', d='Detalle de producto a sangre con ticker de materiales abajo.', lv='C',
              L='full', m=('i', p, '50% 50%'), pos='tl', bg='#888',
              kk='detalle · el nudo', h1='un nudo<br><span class="se">bien hecho.</span>', hc='fu lo xl', sb='Soga de escalada de 10 mm, trenzada a mano.',
              cta='Ver de cerca', ex=ticker('10 mm · Soga de escalada · Mosquetón de aluminio · Lavable · ', C['pink'], W))
    p = pick('12', '13', '15')
    if p: add(t='Afgano y tormenta', d='Split: placa lila contra el cielo gris de tormenta y el pasto verde.', lv='B',
              L='split', m=('i', p, '50% 35%'), pl=(C['lilac'], K), nav=K, navp=K, bg=C['lilac'],
              kk='correa esmeralda', h1='aunque<br><span class="se">llueva.</span>', hc='fu lo xl', sb='La soga se lava y se seca en una tarde.',
              cta='Ver esmeralda', cta_c=(C['emerald'], W))
    return H

def build_heroes():
    global PFX
    PFX = ''
    _uid[0] = 0
    H = heroes()
    nv = sum(1 for h in H if h.get('v'))
    arts = []
    for i, h in enumerate(H, 1):
        chips = f'<span>Logo: {LOGO_NAMES[h["lv"]]}</span>' + ('<span class="v">cielo animado · video</span>' if h.get('v') else '<span>foto v3</span>')
        arts.append(f'<article class="hr"><div class="hh"><span class="k2">{i:02d}</span><h2>{h["t"]}</h2><p class="mut">{h["d"]}</p>'
                    f'<div class="chips">{chips}</div></div><div class="pair"><div class="bw"><div class="chrome"><i></i><i></i><i></i><span>inu.ikon.com.ar</span></div>'
                    f'{frame(h, 1440, 900)}</div><div class="phone">{frame(h, 390, 844)}</div></div></article>')
    legend = ''.join(f'<div>{logo(v, "clamp(1.4rem,5vw,2.6rem)", "#111")}<b>{LOGO_NAMES[v]}</b><small>{d}</small></div>' for v, d in [
        ('A', 'La actual: Futura (Jost) + BY + la marca ikon.'), ('B', 'INU en Bagel Fat One, la más simpática.'),
        ('C', 'Trazo redondo parejo, como una soga.'), ('D', 'La U lleva la chapita colgando.')])
    page = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Heroes web v003</title><meta name="robots" content="noindex">{FONTS}<style>{HERO_CSS}{LOGO_CSS}/* owner's note 2026-12-01: split panel text centred and much bigger; centred in mobile too */
.sp .pl{{align-items:center!important;text-align:center}}
.sp .pl h1{{font-size:min(9.2cqw,17cqh)!important}}
@container (max-width:700px){{.sp .pl h1{{font-size:min(13cqw,8.5cqh)!important}}.sp .pl{{align-items:center!important;text-align:center}}}}
</style></head><body>
<header class="top"><p class="k2" style="color:#5b5b63">INU BY IKON · 30-11-2026 · V003</p><h1 class="t">heroes web, <em>cielo y soga</em></h1>
<p class="lead">Tercera tanda, con las fotos nuevas de película: {len(H)} heroes, {nv} con video en loop (cielo animado y estudio). Fotos de cielo a sangre con letra blanca, splits de dos colores (la placa nunca repite el color de la foto), blanco y negro con el collar como único color, la vista desde la correa, gente que hace, chapita de metal, tickers y sellos. Cada uno en un navegador de escritorio (1440×900) y un celular (390×844) con barra de estado: el menú arranca debajo de la hora. El botón queda siempre a más de 96 px del borde de abajo.</p>
<p class="mut">Cuatro logos rotan entre las piezas; cada una dice cuál usa. Precios borrador en ARS. Volver a <a href="heroes-v002.html">los heroes v002</a> · <a href="store-v3/index.html">tiendas v3</a> · <a href="feeds-v002.html">feeds v002</a>.</p>
<div class="legend">{legend}</div></header>
{''.join(arts)}
<script>
(function(){{function fit(){{document.querySelectorAll('.vp').forEach(function(v){{var w=+v.dataset.w,h=+v.dataset.h,s=v.clientWidth/w;v.style.height=(h*s)+'px';var st=v.querySelector('.stage');st.style.width=w+'px';st.style.height=h+'px';st.style.transform='scale('+s+')'}})}}
fit();addEventListener('resize',fit);if(window.ResizeObserver)new ResizeObserver(fit).observe(document.body);
var rm=matchMedia('(prefers-reduced-motion: reduce)');function mo(){{document.querySelectorAll('video').forEach(function(v){{if(rm.matches){{v.pause();v.removeAttribute('autoplay')}}else{{v.play&&v.play().catch(function(){{}})}}}})}}mo();rm.addEventListener&&rm.addEventListener('change',mo);}})();
</script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    (ROOT / 'heroes-v003.html').write_text(page)
    if os.environ.get('V3_CHECK'):  # one page per frame at native size, for headless screenshots
        cd = ROOT / '_v3check'
        cd.mkdir(exist_ok=True)
        PFX = '../'
        for i, h in enumerate(H, 1):
            for tag, w, hh in (('d', 1440, 900), ('m', 390, 844)):
                (cd / f'h{i:02d}-{tag}.html').write_text(page.split('<body>')[0] + f'<body style="margin:0;width:{w}px">' + frame(h, w, hh).replace('class="vp"', f'class="vp" style="width:{w}px"') +
                    "<script>document.querySelectorAll('.vp').forEach(function(v){v.style.height=v.dataset.h+'px';var s=v.querySelector('.stage');s.style.width=v.dataset.w+'px';s.style.height=v.dataset.h+'px'})</script></body></html>")
        PFX = ''
    print(f'heroes-v003.html  {len(H)} heroes, {nv} with video')

# ═════════════════════════ STORES ═════════════════════════
def products():
    """name, price, cuotas, image candidates, colour dots"""
    R = [
        ('Correa de soga 1,8 m', 54000, ['84', '44', 'images/_thumbs/41-product-leashes-white.jpg'], 'correa'),
        ('Correa manos libres', 55000, ['46', 'images/_thumbs/46-product-crossbody-hook.jpg'], 'correa'),
        ('Collar trenzado', 24000, ['45', 'images/_thumbs/45-product-collar-tower.jpg'], 'collar'),
        ('Chapita de metal grabada', 15000, ['57', '56', '58', 'pinterest/_thumbs/83-chapita-bronce.jpg'], 'collar'),
        ('Kit correa + collar', 74900, ['53', 'images/_thumbs/50-product-gift-box.jpg'], 'kit'),
        ('Arnés de soga', 42000, ['images/_thumbs/48-product-harness-basenji.jpg'], 'arnes'),
        ('Cama redonda naranja', 89000, ['68'], 'cama'),
        ('Bálsamo de patas', 14500, ['70'], 'cuidado'),
        ('Bowl de terrazo', 32000, ['79'], 'casa'),
        ('Plato de cena verde', 28000, ['69'], 'casa'),
        ('Nudo de soga', 9500, ['71', 'images/_thumbs/40-product-heart-knot.jpg'], 'juguete'),
        ('Lata de galletitas', 11000, ['78'], 'regalo'),
        ('Buzo INU para humanos', 48000, ['80'], 'humano'),
        ('Gorro tejido', 26000, ['81'], 'humano'),
        ('Toallón de baño', 29000, ['82'], 'cuidado'),
        ('Bolsa de tela', 18000, ['74', '54'], 'regalo'),
        ('Set de stickers y pins', 8500, ['77', '73'], 'regalo'),
        ('Papelería INU', 12000, ['75', '72'], 'regalo'),
        ('Correa set completo', 56000, ['images/_thumbs/43-product-set-grid.jpg'], 'correa'),
        ('Collar en colores', 24000, ['images/_thumbs/49-product-collar-grid.jpg'], 'collar'),
    ]
    out = []
    for n, pr, c, k in R:
        p = pick(*c)
        if p:
            out.append(dict(n=n, pr=pr, img=p, k=k))
    return out

def ars(n):
    return '$' + f'{n:,.0f}'.replace(',', '.')

def cuotas(n):
    return f'6 × {ars(round(n / 6))} sin interés'

DOTS = [C['cobalt'], C['pink'], C['tang'], C['sage'], C['butter'], C['emerald'], C['lilac'], C['red']]

def pcard(p, i, tag=None):
    dots = ''.join(f'<i style="--c:{DOTS[(i + j) % len(DOTS)]}"></i>' for j in range(4))
    t = f'<span class="chip tg">{tag}</span>' if tag else ''
    return (f'<a class="pc" href="#"><div class="pic">{t}{img(p["img"], "50% 50%", cls="", alt=p["n"])}</div>'
            f'<h3>{p["n"]}</h3><div class="pr"><b>{ars(p["pr"])}</b><small>{cuotas(p["pr"])}</small></div><div class="dots">{dots}</div></a>')

def stars(n=5):
    return '<span class="stars" aria-label="5 de 5">' + '★' * n + '</span>'

CHECK_CSS = os.environ.get('V3_CHECK_TALL') and '.hero,.rv3 .cover{height:776px!important;min-height:0!important}.story{height:760px!important}' or ''

def store_page(cfg, prods):
    global PFX
    PFX = '../'
    lv = cfg['lv']
    # products: wanted kinds first, then fill
    want = cfg.get('want', [])
    chosen = [p for k in want for p in prods if p['k'] == k]
    seen = []
    for p in chosen + prods:
        if p['n'] not in [s['n'] for s in seen]:
            seen.append(p)
    grid = ''.join(pcard(p, i, cfg.get('tag') if i < 2 else None) for i, p in enumerate(seen[:8]))
    cats = ''
    for name, cands in cfg['cats']:
        pth = pick(*cands)
        if pth:
            cats += f'<a class="cat" href="#"><div class="pic">{img(pth, "50% 45%", cls="")}</div><span>{name}</span></a>'
    revs = ''.join(f'<figure class="rev">{stars()}<q>{q}</q><small>{who}</small></figure>' for q, who in cfg['revs'])
    page = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · {cfg['title']}</title><meta name="robots" content="noindex">
{FONTS}
<link rel="stylesheet" href="v3.css"><style>{LOGO_CSS}{cfg.get('css', '')}{CHECK_CSS}</style>
</head><body class="{cfg['cls']}">
<div class="bar"><a href="index.html">← Tiendas v3</a><span>Envío gratis en CABA desde $60.000</span><span>6 cuotas sin interés</span><span>Cambios por 30 días</span></div>
<header class="hdr">{logo(lv, '1.9rem', 'var(--lkc)', 'a', 'index.html')}
<nav aria-label="Categorías"><a href="#">Correas</a><a href="#">Collares</a><a href="#">Arneses</a><a href="#">Camas</a><a href="#">Cuidado</a><a href="#">Regalos</a></nav>
<div class="act"><a class="cart" href="#" aria-label="Carrito, 0 productos">Carrito <b>0</b></a></div></header>
<main>
{cfg['hero']}
<section class="sec"><div class="sh"><h2>{cfg['cat_h']}</h2><p>{cfg['cat_p']}</p></div><div class="cats">{cats}</div></section>
<section class="sec"><div class="sh"><h2>{cfg['grid_h']}</h2><p>Precios en pesos, 6 cuotas sin interés con todas las tarjetas.</p></div><div class="g g4">{grid}</div></section>
{cfg['edit']}
<section class="sec"><div class="sh"><h2>{cfg.get('rev_h', 'Lo que dicen')}</h2><p>4,9 de 5 en 1.214 reseñas. {stars()}</p></div><div class="g g3">{revs}</div></section>
</main>
<footer class="ft"><div class="ft__g"><div>{logo(lv, 'clamp(2.4rem,4.4vw,4.4rem)', 'currentColor')}<p>{cfg.get('ft', 'Correas, collares y arneses de soga de escalada. Hechos en Buenos Aires por la gente de ikon.')}</p></div>
<div><h4>Tienda</h4><ul><li>Correas</li><li>Collares</li><li>Arneses</li><li>Camas</li><li>Kits y regalos</li></ul></div>
<div><h4>Ayuda</h4><ul><li>Envíos y cambios</li><li>Guía de talles</li><li>Cuidado de la soga</li><li>Contacto</li></ul></div>
<div><h4>Seguinos</h4><ul><li>Instagram @ikonlamps</li><li>TikTok</li><li>Pinterest</li><li><a href="index.html">Ver las otras tiendas v3</a></li></ul></div></div>
<div class="ft__low"><span>© 2026 ikon · Buenos Aires</span><span>Tienda de muestra · {cfg['title']}</span></div></footer>
<script>(function(){{var rm=matchMedia('(prefers-reduced-motion: reduce)');document.querySelectorAll('video').forEach(function(v){{if(rm.matches){{v.pause()}}else{{v.play&&v.play().catch(function(){{}})}}}})}})();</script>
<script src="../web/strips.js?v=1" defer></script><script src="../../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    (ROOT / 'store-v3' / cfg['file']).write_text(page)
    return cfg

STORE_CSS = """/* INU by ikon · store v3 · shared styles (built by ../v3_build.py, edit there).
   Fit rules: hero = viewport − bar − header − 24px; type capped by cqw and svh; first CTA ≥96px above the bottom
   (the hub nav pill sits bottom-centre). Every plate next to a photo uses a colour different from that photo. */
*{box-sizing:border-box}
html{font-size:clamp(15px,calc(.45vw + 8.6px),21px);-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Poppins,system-ui,sans-serif;line-height:1.5;overflow-wrap:break-word;overflow-x:clip;
  --bg:#F3F3F5;--card:#E8E8EC;--ink:#111;--mut:#55555C;--acc:#07399C;--lkc:#111;--disp:'Bagel Fat One',Poppins,sans-serif;--dw:400;--dt:none;--dl:.95;
  --g:clamp(16px,3.4vw,96px);--gap:clamp(8px,1vw,20px);--r:clamp(14px,1.3vw,28px);--barh:2.3rem;--hh:4.2rem}
img,video{display:block;max-width:100%}a{color:inherit}h1,h2,h3,p,figure,blockquote{margin:0}ul{margin:0;padding:0;list-style:none}
.d{font-family:var(--disp);font-weight:var(--dw);line-height:var(--dl);text-transform:var(--dt)}
.bar{height:var(--barh);background:var(--barc,#111);color:var(--bart,#fff);font-size:.72rem;font-weight:500;display:flex;align-items:center;justify-content:center;gap:2.4em;padding:0 var(--g);overflow:hidden;white-space:nowrap}
.bar a{font-weight:700;text-decoration:none;margin-right:auto}.bar span:last-child{margin-right:auto}
.hdr{height:var(--hh);display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:1rem;padding:0 var(--g)}
.hdr .lg{justify-self:start}
.hdr nav{display:flex;gap:1.5rem;font-size:.84rem;font-weight:600}.hdr nav a{text-decoration:none}.hdr nav a:hover{text-decoration:underline;text-underline-offset:.35em}
.act{justify-self:end;display:flex;gap:.8rem;align-items:center;font-size:.84rem;font-weight:600}
.act .cart{display:inline-flex;gap:.4em;align-items:center;text-decoration:none}.act .cart b{background:var(--acc);color:#fff;border-radius:99px;min-width:1.4em;text-align:center;font-size:.72rem;padding:.1em .4em}
.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:99px;padding:.85em 1.6em;font-weight:600;text-decoration:none;white-space:nowrap;background:var(--bc,#111);color:var(--bt,#fff);border:2px solid var(--bc,#111);line-height:1.2}
.btn.line{background:transparent;color:inherit;border-color:currentColor}
.btns{display:flex;flex-wrap:wrap;gap:.6rem}
.chip{display:inline-block;align-self:flex-start;background:var(--chc,#111);color:var(--cht,#fff);font-size:.7rem;font-weight:600;border-radius:99px;padding:.45em 1.1em;letter-spacing:.02em}
/* hero */
.hero{--top:calc(var(--barh) + var(--hh));display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--gap);padding:0 var(--g);height:calc(100svh - var(--top) - 24px);min-height:25rem}
.hero.w{grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}.hero.rv>.plate{order:2}
.plate{background:var(--c);color:var(--t);border-radius:var(--r);container-type:inline-size;min-height:0;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;gap:1rem;
  padding:clamp(1.3rem,min(4.5cqw,5svh),3.6rem) clamp(1.3rem,5cqw,3.6rem) max(clamp(1.3rem,min(4.5cqw,5svh),3.6rem),80px)}
.plate h1{font-family:var(--disp);font-weight:var(--dw);text-transform:var(--dt);font-size:min(15cqw,12svh);line-height:var(--dl);letter-spacing:-.005em}
.plate .sub{font-size:clamp(.95rem,min(2.6cqw,2.4svh),1.35rem);font-weight:500;max-width:30em;margin-bottom:min(1.2rem,2svh)}
.plate .meta{font-size:.78rem;font-weight:500;margin-top:.8rem;opacity:.9}
.pic{position:relative;border-radius:var(--r);overflow:hidden;min-height:0;background:var(--pc,var(--card))}
.pic>img,.pic>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--op,50% 40%)}
.pic>video.lb{transform:scale(1.09)}
.hero.full{grid-template-columns:minmax(0,1fr);position:relative}
.hero.full .pic{grid-area:1/1}
.hero.full .over{grid-area:1/1;align-self:end;justify-self:start;z-index:2;margin:0 0 max(80px,4vw) clamp(1rem,3vw,3rem);width:min(40rem,calc(100% - 2rem));height:auto;padding-bottom:clamp(1.3rem,3vw,2.6rem)}
.hero.full .over h1{font-size:min(14cqw,11svh)}
.hero.bare .over{background:none;padding-left:0}
.hero.bare .pic::after{content:"";position:absolute;inset:0;background:rgba(0,0,0,.16)}
@media (max-width:860px){
  .hero,.hero.w{grid-template-columns:minmax(0,1fr);grid-template-rows:auto minmax(9rem,1fr);height:auto;min-height:calc(100svh - var(--top) - 24px)}
  .hero.rv>.plate{order:0}
  .plate{padding:1.4rem 1.3rem 1.4rem}
  .plate h1{font-size:min(14cqw,7.6svh)}
  .hero.full{grid-template-rows:minmax(0,1fr);height:calc(100svh - var(--top) - 24px)}
  .hero.full .over{margin:0 .8rem 96px;width:calc(100% - 1.6rem)}
  .hero.full .over h1{font-size:min(13cqw,7svh)}
  .hdr nav{display:none}.hdr{grid-template-columns:minmax(0,1fr) auto}
  .bar span{display:none}.bar span:nth-of-type(2){display:inline;margin-right:auto}
}
/* sections */
.sec{padding:clamp(3rem,6vw,7rem) var(--g) 0}
.sh{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:.6rem 2rem;margin-bottom:clamp(1.2rem,2.4vw,2.6rem)}
.sh h2{font-family:var(--disp);font-weight:var(--dw);text-transform:var(--dt);font-size:clamp(2rem,5vw,5.6rem);line-height:var(--dl)}
.sh p{color:var(--mut);max-width:40ch;font-size:.95rem}
.g{display:grid;gap:var(--gap)}.g>*{min-width:0}
.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}
@media (max-width:860px){.g3,.g4{grid-template-columns:repeat(2,minmax(0,1fr))}.g3.one{grid-template-columns:minmax(0,1fr)}}
/* categories */
.cats{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:var(--gap)}
.cat{text-decoration:none;font-weight:600;font-size:.92rem;display:flex;flex-direction:column;gap:.6rem}
.cat .pic{aspect-ratio:1}
@media (max-width:860px){.cats{grid-template-columns:repeat(3,minmax(0,1fr))}}
/* product card */
.pc{display:block;text-decoration:none}
.pc .pic{aspect-ratio:4/5;margin-bottom:.7rem}
.pc .tg{position:absolute;left:.7rem;top:.7rem;z-index:2}
.pc h3{font-size:1rem;font-weight:600;line-height:1.25}
.pc .pr{display:flex;justify-content:space-between;align-items:baseline;gap:.2rem .5rem;flex-wrap:wrap}
.pc .pr b{font-weight:700}.pc .pr small{color:var(--mut);font-size:.76rem}
.dots{display:flex;gap:.25rem;margin-top:.45rem}.dots i{width:.8rem;height:.8rem;border-radius:50%;background:var(--c)}
/* story rows */
.story{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:var(--gap)}
.story.rv>.plate{order:2}
.story .plate{padding-bottom:clamp(1.3rem,4cqw,3.6rem)}
.story .plate h2{font-family:var(--disp);font-weight:var(--dw);text-transform:var(--dt);font-size:min(12cqw,10svh);line-height:var(--dl)}
@media (min-width:861px){.story{height:min(calc(100svh - 7rem),52vw);min-height:28rem}}
@media (max-width:860px){.story{grid-template-columns:minmax(0,1fr)}.story .pic{aspect-ratio:4/5}.story.rv>.plate{order:0}}
/* reviews */
.rev{background:var(--card);border-radius:var(--r);padding:clamp(1.2rem,2vw,2rem);display:flex;flex-direction:column;gap:.8rem}
.rev q{font-weight:500;font-size:1.02rem;line-height:1.4}.rev small{color:var(--mut)}
.stars{letter-spacing:.12em;color:var(--star,#E8A400)}
@media (max-width:860px){.g3:has(.rev){grid-template-columns:minmax(0,1fr)}}
/* misc */
.vid{position:relative;border-radius:var(--r);overflow:hidden;background:#111}
.vid video{width:100%;height:100%;object-fit:cover}
.mq{overflow:hidden;white-space:nowrap;background:var(--mqb,#111);color:var(--mqt,#fff);font-family:var(--disp);font-size:clamp(1.4rem,3vw,2.6rem);padding:.4em 0;margin-top:clamp(3rem,6vw,7rem);text-transform:var(--dt)}
.mq div{display:inline-flex;animation:mq 40s linear infinite}.mq span{padding-right:1.2em}
@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.mq div{animation:none}}
.cols{column-count:3;column-gap:clamp(1rem,3vw,3rem);font-size:.98rem}
.cols p{margin-bottom:1rem}
.pull{font-family:'Instrument Serif',Georgia,serif;font-style:italic;font-size:clamp(2rem,5vw,5rem);line-height:1;max-width:18ch}
@media (max-width:860px){.cols{column-count:1}}
/* footer */
.ft{margin-top:clamp(4rem,8vw,9rem);background:var(--fbg,#111);color:var(--ftx,#fff);padding:clamp(2.4rem,5vw,5rem) var(--g) 7rem}
.ft__g{display:grid;grid-template-columns:minmax(0,1.6fr) repeat(3,minmax(0,1fr));gap:2rem}
.ft h4{font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;margin:0 0 .7rem;opacity:.7}
.ft li{font-size:.9rem;padding:.18rem 0}.ft p{font-size:.88rem;opacity:.85;margin-top:1rem;max-width:34ch}
.ft__low{display:flex;flex-wrap:wrap;gap:.5rem 2rem;justify-content:space-between;font-size:.76rem;opacity:.7;margin-top:2.4rem}
@media (max-width:860px){.ft__g{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.ft__g>:first-child{grid-column:1/-1}}
"""

def mq(text):
    t = f'<span>{text}</span>' * 4
    return f'<div class="mq" aria-hidden="true"><div>{t}{t}</div></div>'

def stores():
    prods = products()
    K = C['ink']; W = C['white']
    cfgs = []
    cats_std = [('Correas', ['84', '44', '63', 'images/_thumbs/41-product-leashes-white.jpg']), ('Collares', ['45', '31', 'images/_thumbs/45-product-collar-tower.jpg']),
                ('Arneses', ['11', 'images/_thumbs/48-product-harness-basenji.jpg']), ('Camas', ['68', '40', 'images/_thumbs/70-puppy-rope-nest-butter.jpg']),
                ('Cuidado', ['70', '82', 'images/_thumbs/84-rescatado-viejito-sage.jpg']), ('Regalos', ['53', '78', 'images/_thumbs/50-product-gift-box.jpg'])]

    def story(pic, c, t, h2, txt, btn, bc, btt, rv=False, kk=''):
        ch = f'<span class="chip" style="--chc:{t};--cht:{c}">{kk}</span>' if kk else ''
        return (f'<section class="sec"><div class="story{" rv" if rv else ""}"><div class="plate" style="--c:{c};--t:{t}">{ch}<h2>{h2}</h2>'
                f'<div><p class="sub">{txt}</p><a class="btn" href="#" style="--bc:{bc};--bt:{btt}">{btn}</a></div></div>'
                f'<div class="pic">{pic}</div></div></section>')

    # 1 Cielo
    p1 = pick('01', '06')
    cfgs.append(dict(file='cielo.html', title='Cielo', cls='ci', lv='C', want=['correa', 'collar'],
        blurb='Tienda celeste: el cielo de las fotos nuevas manda; video a sangre, categorías redondas como nubes y letra blanca.',
        css=""".ci{--bg:#EAF3FB;--card:#DCEAF6;--acc:#07399C;--barc:#07399C;--bart:#fff;--fbg:#07399C;--lkc:#07399C;--disp:Futura,Jost,sans-serif;--dw:700;--dt:lowercase;--dl:.92;--mqb:#FED869;--mqt:#07399C}
.ci .sh h2,.ci .plate h1,.ci .story h2{letter-spacing:-.03em}.ci .sh h2 em,.ci h1 em,.ci h2 em{font-family:'Instrument Serif',serif;font-weight:400}
.ci .cat .pic{border-radius:50%;width:100%}.ci .cat{text-align:center;align-items:center}
.ci .hero.full .over{color:#fff}.ci .hero.full .over h1{font-size:min(15cqw,13svh)}""",
        hero=f'<section class="hero full bare">{"<div class=pic style=--pc:#6f9bd6>" + vid("videos/cielo-01-borzoi.mp4", p1, "50% 40%", cls="") + "</div>" if p1 else ""}'
             f'<div class="plate over" style="--c:transparent;--t:#fff"><span class="chip" style="--chc:#fff;--cht:#07399C">Nuevo · cielo animado</span>'
             f'<h1 style="margin-top:.6rem">el cielo <em>también se pasea.</em></h1><div><p class="sub">Correas y collares de soga de escalada en diez colores. Desde $24.000 o 6 cuotas.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#fff;--bt:#07399C">Comprar correas</a><a class="btn line" href="#">Ver collares</a></div></div></div></section>',
        cat_h='Elegí por <em>nube</em>', cat_p='Seis categorías, todas con el mismo cielo de fondo.',
        cats=cats_std, grid_h='Lo más <em>pedido</em>',
        edit=mq('Mirá para arriba · Soga de escalada · 6 cuotas sin interés · Envíos a todo el país · ') +
             story(img(pick('14', '09') or pick('10'), '50% 35%', cls=''), C['tang'], K, 'nube <em>con collar.</em>',
                   'Ocho perros fotografiados desde abajo, cada uno con su color. El samoyedo eligió cobalto.', 'Ver la serie cielo', K, W, kk='La serie') +
             story(vid('videos/cielo-02-salchicha.mp4', pick('02') or '', '58% 40%', cls=''), C['butter'], K, 'arriba, <em>salchicha.</em>',
                   'Collar trenzado naranja, talle S. Sostenelo alto.', 'Comprar collar', C['cobalt'], W, rv=True, kk='Video'),
        revs=[('Le compré el cobalto al samoyedo y ahora lo veo desde la otra cuadra.', 'Lucía, Belgrano'),
              ('La soga es gruesa pero liviana. No se enreda ni con dos perros.', 'Martín, Colegiales'),
              ('Llegó en dos días y con la chapita grabada. Divino.', 'Sofi, Caballito')]))
    # 2 Blanco y negro
    cfgs.append(dict(file='blanco-y-negro.html', title='Blanco y negro', cls='bn', lv='A', want=['collar', 'correa'],
        blurb='Todo en blanco y negro, salvo los collares. Tipografía condensada enorme y el color solo donde está el producto.',
        css="""@import url('https://fonts.googleapis.com/css2?family=Anton&display=swap');
.bn{--bg:#F2F2F2;--card:#E4E4E4;--ink:#0B0B0B;--mut:#555;--acc:#E41614;--barc:#0B0B0B;--fbg:#0B0B0B;--lkc:#0B0B0B;--disp:Anton,Impact,sans-serif;--dw:400;--dt:uppercase;--dl:.88;--mqb:#E41614;--mqt:#fff;--star:#0B0B0B}
.bn .pc .pic img,.bn .cat .pic img{filter:grayscale(1) contrast(1.05)}.bn .pc:hover .pic img{filter:none}
.bn .plate h1{font-size:min(19cqw,15svh)}.bn .sh h2{font-size:clamp(2.6rem,7vw,8rem)}
.bn .hl{color:var(--hc)}.bn .dots i{outline:2px solid #0B0B0B;outline-offset:1px}""",
        hero=f'<section class="hero w"><div class="plate" style="--c:#0B0B0B;--t:#fff"><span class="chip" style="--chc:#E41614;--cht:#fff">El color lo pone el collar</span>'
             f'<h1>TODO GRIS.<br><span class="hl" style="--hc:#FC6A21">MENOS</span><br>EL COLLAR.</h1><div><p class="sub">Collares trenzados en diez colores. $24.000 o 6 × $4.000.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#fff;--bt:#0B0B0B">Elegir color</a></div></div></div>'
             f'<div class="pic" style="--pc:#9a9a9a">{vid("videos/anim-06-sheepdog-stack.mp4", poster("anim-06-sheepdog-stack"), "50% 30%", True, cls="")}</div></section>',
        cat_h='Blanco, negro y uno', cat_p='Las fotos en gris; el color, cuando pasás el mouse.',
        cats=[('Correas', ['63', '84']), ('Collares', ['59', '45']), ('Rojo', ['59']), ('Cobalto', ['60']), ('Lima', ['61']), ('Naranja', ['62'])],
        grid_h='Elegí el color',
        edit=story(img(pick('60', '59') or pick('14'), '50% 40%', cls=''), C['cobalt'], W, 'UN SOLO<br>COLOR.', 'El gran danés de cobalto. Todo lo demás es gris.', 'Ver cobalto', W, K, kk='Cobalto') +
             story(img(pick('62', '61') or pick('10'), '50% 40%', cls=''), C['tang'], K, 'NARANJA<br>MECÁNICA.', 'El bulldog no sonríe; el collar sí.', 'Ver naranja', K, W, rv=True, kk='Mandarina') +
             mq('Rojo La Boca · Cobalto · Lima · Mandarina · Rosa chicle · Manteca · Salvia · '),
        revs=[('Hice la foto en blanco y negro como en la tienda. Quedó para enmarcar.', 'Tomás, Villa Crespo'),
              ('El rojo es rojo de verdad, no se lava.', 'Carla, Almagro'),
              ('Compré lima para el galgo. Se ve desde el auto.', 'Diego, Núñez')]))
    # 3 Gente que hace
    cfgs.append(dict(file='gente-que-hace.html', title='Gente que hace', cls='gq', lv='B', want=['correa', 'collar', 'humano'],
        blurb='Talleres de Buenos Aires con sus perros: ceramistas, DJs, florerías. Crema, ciruela y Bagel.',
        css=""".gq{--bg:#F6F1E7;--card:#ECE5D6;--acc:#4A1332;--barc:#4A1332;--fbg:#4A1332;--lkc:#4A1332;--mqb:#FED869;--mqt:#4A1332}
.gq .people{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gap)}
.gq .people figure .pic{aspect-ratio:4/5}.gq .people figcaption{font-size:.86rem;margin-top:.5rem}.gq .people b{display:block;font-size:1rem}
@media (max-width:860px){.gq .people{grid-template-columns:repeat(2,minmax(0,1fr))}}""",
        hero=f'<section class="hero"><div class="plate" style="--c:#4A1332;--t:#fff"><span class="chip" style="--chc:#FED869;--cht:#4A1332">Gente que hace · serie 01</span>'
             f'<h1>oficio, con perro abajo.</h1><div><p class="sub">Doce talleres de Buenos Aires y los perros que les cuidan la puerta. Todos con soga INU.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#FED869;--bt:#4A1332">Conocer la serie</a><a class="btn line" href="#">Comprar</a></div></div></div>'
             f'<div class="pic" style="--pc:#d9d2c3">{vid("videos/reel-02-mujeres-y-perros.mp4", poster("reel-02-mujeres-y-perros"), "50% 30%", cls="")}</div></section>',
        cat_h='Por taller', cat_p='Lo que usa cada uno, en un clic.',
        cats=[('Ceramista', ['17']), ('Ilustradora', ['18']), ('Florista', ['20']), ('DJ', ['21']), ('Carpintero', ['25']), ('Serigrafía', ['28'])],
        grid_h='Lo que usan en el taller', tag='En el taller',
        edit=(lambda ims: f'<section class="sec"><div class="sh"><h2>Doce talleres</h2><p>Fotos de la serie, en orden de visita.</p></div><div class="people">' +
              ''.join(f'<figure><div class="pic">{img(p, "50% 40%", cls="")}</div><figcaption><b>{n}</b>{d}</figcaption></figure>' for p, n, d in ims) + '</div></section>')(
              [(pick(a), n, d) for a, n, d in [('19', 'Tatuador', 'Villa Crespo · collar rosa'), ('22', 'Arquitecta', 'Palermo · collar lima'),
                                                ('23', 'Cocinero', 'San Telmo · collar manteca'), ('24', 'Fotógrafa', 'Recoleta · correa lila'),
                                                ('26', 'Bandoneonista', 'Boedo · collar rojo'), ('27', 'Diseñadora', 'Once · collar bordó'),
                                                ('17', 'Ceramista', 'Chacarita · correa crema'), ('28', 'Serigrafista', 'Barracas · collar mandarina')] if pick(a)]) +
             story(img(pick('20', '18') or '', '50% 40%', cls=''), C['cobalt'], W, 'flores, barro y soga.', 'La florista de Colegiales y su jack. El collar mandarina hace juego con las dalias.', 'Ver mandarina', C['butter'], K, kk='Taller 04'),
        revs=[('Lo uso en el taller todo el día: no se mancha con arcilla, o se lava fácil.', 'Paula, ceramista'),
              ('Mi perra duerme debajo de las bandejas. La correa queda colgada al lado de los auriculares.', 'Nico, DJ'),
              ('Compré el buzo también. Ya no sé quién es el modelo.', 'Juana, ilustradora')]))
    # 4 Desde la correa
    cfgs.append(dict(file='desde-la-correa.html', title='Desde la correa', cls='dc', lv='D', want=['correa', 'arnes'],
        blurb='Todo en primera persona: la mano, la soga y el perro adelante. Video a la altura del perro y fotos POV.',
        css=""".dc{--bg:#FBF4EC;--card:#F1E6D8;--acc:#FB2980;--barc:#FB2980;--bart:#111;--fbg:#111;--lkc:#111;--disp:'Instrument Serif',Georgia,serif;--dw:400;--dl:.92;--mqb:#111;--mqt:#FED869}
.dc .plate h1,.dc .sh h2,.dc .story h2{font-style:italic}
.dc .hero.full .over h1{font-size:min(15cqw,12svh)}
.dc .pov{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gap)}.dc .pov .pic{aspect-ratio:3/4}
.dc .pov figcaption{font-size:.86rem;margin-top:.5rem}
@media (max-width:860px){.dc .pov{grid-template-columns:minmax(0,1fr)}}""",
        hero=f'<section class="hero full"><div class="pic" style="--pc:#6b8a4a">{vid("videos/cielo-06-pov-loma.mp4", pick("64", "63"), "50% 55%", True, cls="")}</div>'
             f'<div class="plate over" style="--c:#FED869;--t:#111"><span class="chip">Desde la correa</span><h1 style="margin-top:.6rem">esta vista es tuya.</h1>'
             f'<div><p class="sub">Dos metros de soga y el barrio entero adelante. Correas desde $52.000 o 6 cuotas.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#111;--bt:#fff">Comprar correa</a><a class="btn line" href="#">Guía de largos</a></div></div></div></section>',
        cat_h='¿Por dónde caminás?', cat_p='Vereda, plaza, playa o costanera: un largo para cada una.',
        cats=[('Vereda', ['63', '39']), ('Playa', ['65']), ('Cielo', ['64', '01']), ('Plaza', ['13', '16']), ('Costanera', ['50', '52']), ('Arneses', ['images/_thumbs/48-product-harness-basenji.jpg'])],
        grid_h='Para sostener',
        edit=(lambda ims: f'<section class="sec"><div class="sh"><h2>Tres paseos, tu mano</h2><p>Fotos tomadas desde la correa, sin trípode.</p></div><div class="pov">' +
              ''.join(f'<figure><div class="pic">{img(p, "50% 60%", cls="")}</div><figcaption>{c}</figcaption></figure>' for p, c in ims) + '</div></section>')(
              [(p, c) for p, c in [(pick('63', '39'), 'Vereda de Palermo, 8:10'), (pick('64', '52'), 'Mirando para arriba, 12:40'), (pick('65', '51'), 'Playa, 19:20')] if p]) +
             mq('Vos sostenés · Él guía · Soga de escalada · Agarre acolchado · ') +
             story(img(pick('84', '44') or pick('46') or '', '50% 50%', cls=''), C['cobalt'], W, 'medila en pasos.', 'La de 1,8 m es para la vereda; la de 3 m, para la playa. Las dos con mosquetón de aluminio.', 'Ver largos', C['pink'], W, kk='Guía'),
        revs=[('Saqué la misma foto que la tienda, con la mano y todo. Mi perro posa.', 'Agus, Palermo'),
              ('El agarre no me corta la mano aunque tire. Probado con un labrador.', 'Vero, Saavedra'),
              ('La de 3 m es perfecta para la playa de Pinamar.', 'Juan, Pinamar')]))
    # 5 Regalos y kit de marca
    cfgs.append(dict(file='regalos-kit.html', title='Regalos y kit de marca', cls='rk', lv='B', want=['kit', 'regalo', 'humano'],
        blurb='Packaging, lata de galletitas, papelería, stickers y pins: la tienda como caja de regalo, en rojo y verde.',
        css=""".rk{--bg:#FBF4EC;--card:#F1E6D8;--acc:#C10715;--barc:#015F3D;--fbg:#C10715;--lkc:#C10715;--mqb:#015F3D;--mqt:#FED869}
.rk .tier{border-radius:var(--r);padding:clamp(1.2rem,2.4vw,2.4rem);background:var(--c);color:var(--t);display:flex;flex-direction:column;gap:.8rem}
.rk .tier .btn{align-self:flex-start}.rk .tier h3{font-family:var(--disp);font-weight:400;font-size:clamp(1.6rem,3vw,3rem);line-height:1}.rk .tier p{font-size:.92rem}""",
        hero=f'<section class="hero rv"><div class="plate" style="--c:#C10715;--t:#fff"><span class="chip" style="--chc:#FED869;--cht:#111">Regalos · kit de marca</span>'
             f'<h1>no hace falta envolver.</h1><div><p class="sub">El kit viene en caja, con papel de seda, stickers y chapita grabada. $74.900 o 6 × $12.483.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#FED869;--bt:#111">Armar regalo</a><a class="btn line" href="#">Gift card</a></div></div></div>'
             f'<div class="pic" style="--pc:#7aa6d8">{vid("videos/anim-25-caja-pov.mp4", poster("anim-25-caja-pov"), "50% 40%", True, cls="")}</div></section>',
        cat_h='Por presupuesto', cat_p='Hasta $15.000, hasta $30.000, y el kit completo.',
        cats=[('Hasta $15k', ['77', '73', 'images/_thumbs/40-product-heart-knot.jpg']), ('Lata', ['78']), ('Papelería', ['75', '72']), ('Papel de seda', ['76', '53']), ('Bolsa', ['74', '54']), ('El kit', ['53', 'images/_thumbs/50-product-gift-box.jpg'])],
        grid_h='Para regalar', tag='Regalo',
        edit=f'<section class="sec"><div class="g g3 one">'
             f'<div class="tier" style="--c:#FED869;--t:#111"><h3>Hasta $15.000</h3><p>Nudo de soga, stickers y pins, lata de galletitas.</p><a class="btn" href="#" style="--bc:#111;--bt:#fff">Ver</a></div>'
             f'<div class="tier" style="--c:#015F3D;--t:#fff"><h3>Hasta $30.000</h3><p>Collar trenzado con chapita grabada y papel de seda.</p><a class="btn" href="#" style="--bc:#FED869;--bt:#111">Ver</a></div>'
             f'<div class="tier" style="--c:#07399C;--t:#fff"><h3>El kit, $74.900</h3><p>Correa, collar, chapita, caja y lata. 6 × $12.483.</p><a class="btn" href="#" style="--bc:#fff;--bt:#07399C">Ver</a></div></div></section>' +
             story(img(pick('78', '75', '76') or pick('53') or 'images/_thumbs/50-product-gift-box.jpg', '50% 50%', cls=''), C['emerald'], W, 'la lata, <br>para después.', 'Galletitas de avena para el perro; la lata queda para los botones.', 'Sumar lata · $11.000', C['butter'], K, kk='Detalle') +
             mq('Caja · Papel de seda · Stickers · Chapita grabada · Lata · '),
        revs=[('El papel de seda con el perrito estampado me lo guardé yo.', 'Flor, Núñez'),
              ('Regalo de cumpleaños resuelto en dos clics. Llegó con tarjeta escrita a mano.', 'Pablo, Devoto'),
              ('La lata es hermosa. Las galletitas duraron un día.', 'Meli, Villa Urquiza')]))
    # 6 Barrio en color
    cfgs.append(dict(file='barrio-en-color.html', title='Barrio en color', cls='bc', lv='D', want=['collar', 'correa'],
        blurb='Paredes de colores de Buenos Aires: cada foto con una placa del color opuesto. Maqueta animada en el hero.',
        css=""".bc{--bg:#FFF9E8;--card:#F5ECD2;--acc:#07399C;--barc:#FED869;--bart:#111;--fbg:#07399C;--lkc:#111;--mqb:#FB2980;--mqt:#fff}
.bc .walls{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gap)}
.bc .wall{border-radius:var(--r);overflow:hidden;background:var(--c);color:var(--t);text-decoration:none}
.bc .wall .pic{aspect-ratio:4/5;border-radius:0}.bc .wall div.t{padding:.9rem 1rem 1.1rem}.bc .wall b{font-family:var(--disp);font-weight:400;font-size:1.6rem;line-height:1;display:block}
.bc .wall small{font-size:.8rem}
@media (max-width:860px){.bc .walls{grid-template-columns:repeat(2,minmax(0,1fr))}}""",
        hero=f'<section class="hero"><div class="plate" style="--c:#FB2980;--t:#fff"><span class="chip" style="--chc:#fff;--cht:#FB2980">Diez barrios, diez colores</span>'
             f'<h1>el barrio pone la pared.</h1><div><p class="sub">Vos ponés el color de la soga. Cada collar lleva el nombre de un barrio porteño.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#FED869;--bt:#111">Buscar mi barrio</a></div></div></div>'
             f'<div class="pic" style="--pc:#b9a3d9">{vid("videos/anim-31-diorama.mp4", poster("anim-31-diorama"), "50% 50%", True, cls="")}</div></section>',
        cat_h='Por pared', cat_p='Rojo, verde, azulejo, amarillo, lila.',
        cats=[('Rojo', ['29']), ('Verde', ['30']), ('Azulejo', ['31']), ('La Boca', ['32']), ('Amarillo', ['33']), ('Lila', ['34', '35'])],
        grid_h='Colores de barrio',
        edit=(lambda ws: f'<section class="sec"><div class="sh"><h2>Paredes y placas</h2><p>Nunca la placa del color de la pared.</p></div><div class="walls">' +
              ''.join(f'<a class="wall" href="#" style="--c:{c};--t:{t}"><div class="pic">{img(p, "50% 50%", cls="")}</div><div class="t"><b>{n}</b><small>{s}</small></div></a>' for p, n, s, c, t in ws) + '</div></section>')(
              [(pick(a), n, s, c, t) for a, n, s, c, t in [('29', 'San Telmo', 'pared roja · correa rosa', C['cobalt'], W), ('30', 'Palermo', 'portón verde · correa mandarina', C['pink'], W),
                                                          ('31', 'Boedo', 'azulejo azul · collar manteca', C['tang'], K), ('32', 'La Boca', 'chapa pintada · correa lima', C['plum'], W),
                                                          ('33', 'Almagro', 'banco amarillo', C['cobalt'], W), ('34', 'Chacarita', 'kiosco lila', C['emerald'], W),
                                                          ('35', 'Recoleta', 'balcón', C['red'], W), ('36', 'Colegiales', 'pared celeste', C['tang'], K)] if pick(a)]) +
             mq('San Telmo · Palermo · Boedo · La Boca · Almagro · Chacarita · Recoleta · Colegiales · ') +
             story(img(pick('32', '29') or '', '50% 45%', cls=''), C['lime'], K, 'la boca, en lima.', 'Chapa pintada de rosa y amarillo, correa lima. El perro en la canasta no opinó.', 'Ver lima', K, W, kk='Barrio 04'),
        revs=[('Elegí Boedo porque es mi barrio. El color es manteca, igual que el bar de la esquina.', 'Ceci, Boedo'),
              ('Saqué la foto contra la pared verde de casa. Me la repostearon.', 'Lu, Palermo'),
              ('Tengo tres: San Telmo, La Boca y Chacarita. Ya es colección.', 'Gastón, Barracas')]))
    # 7 Revista de la soga
    p7 = pick('07')
    cfgs.append(dict(file='revista-soga.html', title='Revista de la soga', cls='rv3', lv='C', want=['correa', 'collar', 'cama'],
        blurb='Tienda como revista: masthead enorme sobre video de cielo, nota con columnas, cita destacada y productos como sumario.',
        css=""".rv3{--bg:#F7F3EE;--card:#ECE6DE;--acc:#C10715;--barc:#C10715;--fbg:#111;--lkc:#111;--disp:'Instrument Serif',Georgia,serif;--dw:400;--dl:.92;--mqb:#07399C;--mqt:#fff}
.rv3 .sh h2,.rv3 .story h2{font-style:italic}
.rv3 .cover{position:relative;margin:0 var(--g);height:calc(100svh - var(--barh) - var(--hh) - 24px);min-height:25rem;border-radius:var(--r);overflow:hidden;background:#6f9bd6;color:#fff;container-type:size}
.rv3 .cover video,.rv3 .cover>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.rv3 .cover::after{content:"";position:absolute;inset:0;background:rgba(0,0,0,.16)}
.rv3 .mast{position:absolute;left:4cqw;right:4cqw;top:3cqh;z-index:2;display:flex;justify-content:space-between;align-items:flex-start}
.rv3 .mast .lg{font-size:min(12cqw,22cqh)}.rv3 .mast small{font-weight:600;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;text-align:right}
.rv3 .lines{position:absolute;left:4cqw;bottom:max(96px,7cqh);z-index:2;max-width:34rem;display:grid;gap:.8rem}
.rv3 .lines h1{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;font-size:min(7cqw,10cqh);line-height:.95}
.rv3 .lines p{font-weight:600}
@media (max-width:860px){.rv3 .cover{margin:0 .6rem}.rv3 .mast{flex-direction:column;gap:.6rem}.rv3 .mast .lg{font-size:min(20cqw,16cqh)}.rv3 .mast small{text-align:left}.rv3 .lines h1{font-size:min(12cqw,7cqh)}.rv3 .lines{right:4cqw}}
.rv3 .cols p:first-child::first-letter{font-family:'Bagel Fat One',sans-serif;float:left;font-size:4.2em;line-height:.8;margin:.06em .1em 0 0;color:#C10715}""",
        hero=f'<section class="cover">{vid("videos/cielo-03-tres-asoman.mp4", p7 or poster("anim-27-habla-beagle"), "50% 35%", cls="")}'
             f'<div class="mast">{logo("C", "", "#fff")}<small>Revista de la soga<br>N.º 03 · verano 2026<br>$0, como el envío</small></div>'
             f'<div class="lines"><h1>Tres perros asoman y no se ponen de acuerdo.</h1><p>Pug rosa, corgi azul, jack naranja: la nota de tapa.</p>'
             f'<div class="btns"><a class="btn" href="#" style="--bc:#FED869;--bt:#111">Leer y comprar</a><a class="btn line" href="#">Sumario</a></div></div></section>',
        cat_h='Sumario', cat_p='Seis secciones, como en cualquier revista de domingo.',
        cats=[('Cielo', ['09', '10']), ('Gente', ['18', '21']), ('Barrio', ['31', '30']), ('Blanco y negro', ['61', '59']), ('Detalle', ['45', '44']), ('Regalos', ['78', '53'])],
        grid_h='En esta edición', tag='Nota de tapa',
        edit=f'<section class="sec"><div class="sh"><h2>Por qué soga de escalada</h2><p>Nota de Ana, del taller de ikon.</p></div><div class="cols">'
             '<p>En ikon hacemos lámparas desde hace diez años. Un día alguien trajo un rollo de soga de escalada al taller para colgar una pantalla, y el perro de la casa se lo llevó a la vereda. Ahí empezó todo.</p>'
             '<p>La soga de escalada está hecha para aguantar a una persona colgando de una pared. Un labrador que ve una paloma es bastante menos. Es liviana, no se pudre con la lluvia y se lava en el lavarropas, en programa delicado.</p>'
             '<p>La trenzamos a mano en Buenos Aires, en diez colores con nombre de barrio. El mosquetón es de aluminio, igual que el de las lámparas. La chapita se graba con el nombre del perro y tu teléfono.</p>'
             '<p>¿Lo demás? Las fotos las sacamos mirando para arriba, porque así nos miran ellos.</p></div></section>'
             '<section class="sec"><p class="pull">“Un labrador que ve una paloma es bastante menos que una persona colgando de una pared.”</p></section>' +
             story(img(pick('13', '16') or pick('09') or '', '50% 40%', cls=''), C['red'], W, 'el beagle y el barrilete.', 'Fotonovela en el parque Centenario. Correa mandarina, 1,8 m.', 'Ver la fotonovela', W, C['red'], kk='Pág. 12'),
        revs=[('Leí la nota entera antes de comprar. Me convenció lo del labrador y la paloma.', 'Rocío, Flores'),
              ('Es la primera tienda que me dan ganas de leer.', 'Fede, Coghlan'),
              ('Pedí el kit de la tapa. Igualito.', 'Mica, Parque Chas')]))
    return cfgs, prods

def build_stores():
    global PFX
    d = ROOT / 'store-v3'
    d.mkdir(exist_ok=True)
    (d / 'v3.css').write_text(STORE_CSS)
    PFX = '../'
    cfgs, prods = stores()
    for c in cfgs:
        store_page(c, prods)
    PFX = '../'
    arts = []
    for i, c in enumerate(cfgs, 1):
        arts.append(f'<article class="cc"><div class="hd"><span>{i:02d}</span><h2>{c["title"]}</h2><p>{c["blurb"]} <em>Logo: {LOGO_NAMES[c["lv"]]}.</em></p><a href="{c["file"]}">Abrir la página →</a></div>'
                    f'<div class="pair"><div class="fr dk" data-w="1440" data-h="900"><iframe src="{c["file"]}" title="{c["title"]}, escritorio" loading="lazy" tabindex="-1"></iframe></div>'
                    f'<div class="fr ph" data-w="390" data-h="844"><div class="sb"><b>9:41</b><span><i class="sg"></i><i class="bt"></i></span></div><iframe src="{c["file"]}" title="{c["title"]}, celular" loading="lazy" tabindex="-1"></iframe></div></div></article>')
    page = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Tiendas v3</title><meta name="robots" content="noindex">
{FONTS}
<style>{LOGO_CSS}
*{{box-sizing:border-box}}body{{margin:0;background:#F3F3F5;color:#111;font-family:Poppins,sans-serif;line-height:1.5;overflow-x:clip;--g:clamp(16px,4vw,96px)}}
a{{color:inherit}}h1,h2,p{{margin:0}}
.top{{padding:clamp(2rem,5vw,5rem) var(--g) 1rem}}
.top h1{{font-family:'Bagel Fat One',sans-serif;font-weight:400;font-size:clamp(2.6rem,min(8vw,13svh),7rem);line-height:.95;margin:1rem 0}}
.top p{{max-width:54em;color:#444}}
.cc{{padding:clamp(2rem,4vw,4rem) var(--g);border-top:1px solid #DDDDE3}}.cc:nth-child(even){{background:#fff}}
.hd{{display:grid;grid-template-columns:3rem minmax(0,1fr) minmax(0,1.4fr) auto;gap:.4rem 1.2rem;align-items:baseline;margin-bottom:1.2rem}}
.hd span{{font-weight:700;color:#777}}.hd h2{{font-family:'Bagel Fat One',sans-serif;font-weight:400;font-size:clamp(1.5rem,2.6vw,2.4rem);line-height:1}}
.hd p{{color:#55555C;font-size:.92rem}}.hd a{{font-weight:600;white-space:nowrap}}
.pair{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,15rem);gap:clamp(1rem,2.4vw,2.4rem);align-items:start}}
.fr{{position:relative;overflow:hidden;background:#111;border:6px solid #111}}
.dk{{border-radius:14px}}.ph{{border-radius:28px;border-width:8px;background:#fff}}
.fr iframe{{position:absolute;left:0;top:0;border:0;transform-origin:0 0;pointer-events:none;background:#fff}}
.ph .sb{{position:absolute;left:0;right:0;top:0;height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 26px 0 30px;font-weight:700;font-size:15px;transform-origin:0 0;background:#fff;color:#111;z-index:2}}
.ph .sb span{{display:flex;gap:6px;align-items:center}}.ph .sb .sg{{display:block;width:17px;height:11px;background:#111;clip-path:polygon(0 100%,100% 0,100% 100%)}}
.ph .sb .bt{{display:block;width:24px;height:12px;border:2px solid #111;border-radius:4px;position:relative}}.ph .sb .bt::after{{content:"";position:absolute;inset:1px 5px 1px 1px;background:#111;border-radius:1px}}
@media (max-width:860px){{.hd{{grid-template-columns:2.4rem minmax(0,1fr)}}.hd p,.hd a{{grid-column:2}}.pair{{grid-template-columns:minmax(0,1fr)}}.ph{{width:min(15rem,100%);justify-self:center}}}}
</style></head><body>
<section class="top">{logo('B', 'clamp(2rem,4vw,3.4rem)', '#111', 'a', '../heroes-v003.html')}
<h1>Tiendas v3, siete formatos</h1>
<p>Siete portadas de tienda completas con las fotos nuevas de película y video en loop en cada una: cielo, blanco y negro, gente que hace, desde la correa, regalos y kit de marca, barrio en color y revista. Misma regla para todas: la cabecera entra en la pantalla, el botón queda a más de 96 px del borde de abajo y cada placa de color va al lado de una foto de otro color. Escritorio a 1440×900 y celular a 390×844 con barra de estado arriba. Precios borrador en ARS, reseñas de ejemplo. Volver a <a href="../store-v2/index.html">las tiendas v2</a> · <a href="../heroes-v003.html">heroes v003</a> · <a href="../feeds-v002.html">feeds v002</a>.</p></section>
{''.join(arts)}
<script>(function(){{function fit(){{document.querySelectorAll('.fr').forEach(function(f){{var w=+f.dataset.w,h=+f.dataset.h,i=f.querySelector('iframe'),s=f.clientWidth/w,sb=f.querySelector('.sb'),top=sb?44:0;
i.style.width=w+'px';i.style.height=(h-top)+'px';i.style.transform='translateY('+(top*s)+'px) scale('+s+')';if(sb){{sb.style.width=w+'px';sb.style.transform='scale('+s+')'}}
f.style.height=(h*s+(f.offsetHeight-f.clientHeight))+'px'}})}}fit();addEventListener('resize',fit);if(window.ResizeObserver)new ResizeObserver(fit).observe(document.body)}})();</script>
<script src="../web/strips.js?v=1" defer></script><script src="../../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    (d / 'index.html').write_text(page)
    print(f'store-v3/  index + {len(cfgs)} stores, {len(prods)} products with photos')

# ═════════════════════════ FEEDS ═════════════════════════
FEED_CSS = """
*{box-sizing:border-box}html{font-size:clamp(15px,calc(.4vw + 9px),20px)}
body{margin:0;background:#F3F3F5;color:#111;font-family:Poppins,system-ui,sans-serif;line-height:1.5;overflow-x:clip;--g:clamp(16px,4vw,110px)}
img,video{display:block;max-width:100%}p,h1,h2,h3,figure{margin:0}ul{margin:0;padding:0;list-style:none}a{color:inherit}
.top{padding:clamp(2rem,5vw,5rem) var(--g) 1rem}
.top h1{font-family:Futura,Jost,sans-serif;font-weight:700;text-transform:lowercase;letter-spacing:-.03em;font-size:clamp(2.6rem,7vw,7rem);line-height:.92;margin:1rem 0}
.top h1 em{font-family:'Instrument Serif',serif;font-weight:400}
.top p{max-width:60em;color:#333}
.menu{position:sticky;top:0;z-index:10;background:#F3F3F5;display:flex;gap:1.4rem;overflow-x:auto;padding:.8rem var(--g);border-bottom:1px solid #DCDCE2;scrollbar-width:none;font-weight:600;font-size:.82rem;white-space:nowrap}
.menu a{text-decoration:none;color:#77777F}.menu a:hover{color:#111}
.plan{padding:clamp(3rem,6vw,6rem) var(--g) 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,56rem);gap:clamp(1.5rem,3vw,4rem);align-items:start}
.plan .why{position:sticky;top:4.5rem}
.plan .why .no{font-weight:700;color:#9A9AA2;letter-spacing:.14em;font-size:.78rem}
.plan .why h2{font-family:Futura,Jost,sans-serif;font-weight:700;text-transform:lowercase;letter-spacing:-.02em;font-size:clamp(2rem,4vw,4rem);line-height:.95;margin:.4rem 0 1rem}
.plan .why p{font-size:.95rem;color:#333;margin-bottom:.8rem}.plan .why ul{font-size:.86rem;color:#444}.plan .why li{padding:.2rem 0;border-top:1px solid #DCDCE2}
.plan .why .sw{display:flex;gap:.3rem;margin:.8rem 0}.plan .why .sw i{width:1.6rem;height:1.6rem;border-radius:50%}
@media (max-width:1100px){.plan{grid-template-columns:minmax(0,1fr)}.plan .why{position:static}}
/* the profile */
.ig{background:#fff;border-radius:1.4rem;overflow:hidden;box-shadow:0 1px 0 #DCDCE2;font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;container-type:inline-size}
.ig .bar{display:flex;align-items:center;justify-content:space-between;padding:2.2cqw 3cqw;border-bottom:1px solid #EFEFEF;font-weight:700;font-size:max(14px,2.2cqw)}
.ig .bar span{display:flex;gap:2.4cqw}.ig .bar i{display:block;width:max(18px,2.8cqw);aspect-ratio:1;border:2px solid #111;border-radius:30%}
.ig .pr{display:grid;grid-template-columns:auto minmax(0,1fr);gap:3cqw 6cqw;padding:4cqw 5cqw 2cqw;align-items:center}
.ig .av{width:clamp(72px,17cqw,160px);aspect-ratio:1;border-radius:50%;display:grid;place-items:center;background:#F1F1F3;border:2px solid #fff;outline:3px solid var(--ring,#FB2980);outline-offset:3px;font-family:Futura,Jost,sans-serif;font-weight:700;font-size:clamp(18px,4.2cqw,40px);letter-spacing:.01em;color:#111}
.ig .nm{display:flex;flex-wrap:wrap;align-items:center;gap:1.2cqw 2cqw;font-size:max(15px,2.6cqw)}
.ig .nm b{font-weight:600}.ig .nm em{font-style:normal;background:#EFEFEF;border-radius:.5em;padding:.25em .9em;font-weight:600;font-size:.82em}.ig .nm em.f{background:#0095F6;color:#fff}
.ig .st{display:flex;gap:5cqw;margin-top:1.6cqw;font-size:max(14px,2.2cqw)}.ig .st b{font-weight:700}
.ig .bio{padding:0 5cqw 3cqw;font-size:max(14px,2.15cqw);line-height:1.4}.ig .bio b{display:block}.ig .bio i{color:#737373;font-style:normal;display:block}
.ig .bio a{color:#00376B;font-weight:600;display:block}.ig .bio u{text-decoration:none;font-weight:700}
@media (max-width:600px){.ig .pr{grid-template-columns:minmax(0,1fr)}}
.ig .hls{display:flex;gap:3.6cqw;padding:1cqw 5cqw 3.4cqw;overflow:hidden}
.ig .hl{display:flex;flex-direction:column;align-items:center;gap:1cqw;font-size:max(12px,1.8cqw);flex:none;width:12cqw}
.ig .hl i{display:block;width:12cqw;aspect-ratio:1;border-radius:50%;border:1px solid #DBDBDB;padding:.6cqw;background-clip:content-box;overflow:hidden;position:relative}
.ig .hl i img{position:absolute;inset:.7cqw;width:calc(100% - 1.4cqw);height:calc(100% - 1.4cqw);border-radius:50%;object-fit:cover}
.ig .hl i b{position:absolute;inset:.7cqw;border-radius:50%;display:grid;place-items:center;font-family:'Bagel Fat One',sans-serif;font-weight:400;font-size:3.6cqw}
.ig .tabs{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid #EFEFEF;text-align:center;font-size:max(12px,1.7cqw);font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#8e8e8e}
.ig .tabs span{padding:1.8cqw 0}.ig .tabs span:first-child{color:#111;border-top:1px solid #111;margin-top:-1px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px}
.t{position:relative;aspect-ratio:3/4;overflow:hidden;background:var(--c,#ddd);color:var(--f,#111)}
.t>img,.t>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.t>video.lb{transform:scale(1.09)}
.t .ic{position:absolute;right:2.2cqw;top:2.2cqw;width:4.4cqw;height:4.4cqw;z-index:3;color:#fff;filter:none}
.t .ov{position:absolute;inset:0;z-index:2;display:flex;flex-direction:column;justify-content:flex-end;padding:3.2cqw;color:#fff;background:rgba(0,0,0,.16)}
.t .ov.top{justify-content:flex-start;background:rgba(0,0,0,.16)}
.t .ov h3{font-family:var(--hf,'Bagel Fat One'),sans-serif;font-weight:var(--hw,400);font-size:5cqw;line-height:.95;text-transform:var(--ht,none);letter-spacing:var(--hl,0)}
.t .ov p{font-size:1.9cqw;font-weight:600;margin-top:1cqw}
.t .q{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:3.6cqw}
.t .q h3{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;font-size:4.6cqw;line-height:1}
.t .q.ba h3{font-family:'Bagel Fat One',sans-serif;font-style:normal;font-size:5.2cqw;line-height:.95}
.t .q.an h3{font-family:Anton,sans-serif;font-style:normal;text-transform:uppercase;font-size:7cqw;line-height:.9}
.t .q.fu h3{font-family:Futura,Jost,sans-serif;font-style:normal;font-weight:700;text-transform:lowercase;letter-spacing:-.03em;font-size:5.6cqw;line-height:.95}
.t .q small{font-size:1.8cqw;font-weight:600;letter-spacing:.06em}
.t .q .lg{font-size:4.4cqw}
.t .lc{position:absolute;inset:0;display:grid;place-items:center}.t .lc .lg{font-size:6.2cqw}
.t .old{position:absolute;left:2cqw;bottom:2cqw;z-index:3;font-size:1.6cqw;font-weight:600;background:#fff;color:#111;border-radius:99px;padding:.3em .8em}
"""

ICON_REEL = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><path d="M2.5 8h19M8 2.5l3 5.5M14 2.5l3 5.5"/><path d="M10 11.5v6l5-3z" fill="currentColor"/></svg>'
ICON_CAR = '<svg class="ic" viewBox="0 0 24 24" fill="currentColor"><path d="M7 3h11a3 3 0 0 1 3 3v11h-2V6a1 1 0 0 0-1-1H7z"/><rect x="3" y="7" width="14" height="14" rx="2"/></svg>'

def tile(t, lv):
    k = t[0]
    if k == 'p':  # photo
        p = pick(*t[1])
        if not p: return None
        ic = ICON_CAR if len(t) > 2 and t[2] == 'c' else ''
        return f'<div class="t">{img(p, t[3] if len(t) > 3 else "50% 45%", cls="")}{ic}</div>'
    if k == 'o':  # photo + white type
        p = pick(*t[1])
        if not p: return None
        pos = t[4] if len(t) > 4 else ''
        return f'<div class="t">{img(p, "50% 45%", cls="")}<div class="ov {pos}" style="{t[3]}"><h3>{t[2]}</h3></div></div>'
    if k == 'r':  # reel, autoplay
        src, post = t[1], t[2]
        if not post: return None
        lb = 'anim' in src or 'cielo-05' in src or 'cielo-06' in src
        return f'<div class="t" style="--c:#222">{vid(src, post, "50% 45%", lb, cls="")}{ICON_REEL}</div>'
    if k == 'q':  # quote / graphic card
        bg, fg, style, h, sm = t[1:6]
        return f'<div class="t" style="--c:{bg};--f:{fg}"><div class="q {style}"><h3>{h}</h3><small>{sm}</small></div></div>'
    if k == 'l':  # logo card
        bg, fg, v = t[1:4]
        return f'<div class="t" style="--c:{bg};--f:{fg}"><div class="lc">{logo(v, "", fg)}</div></div>'
    if k == 'x':  # an older ikon post (lamps), below the pivot
        p = pick(*t[1])
        if not p: return None
        return f'<div class="t">{img(p, "50% 45%", cls="")}<span class="old">{t[2]}</span></div>'
    raise ValueError(k)

def feeds():
    W = C['white']; K = C['ink']
    lamp = ('x', ['images/_thumbs/04-leashes-lamp.jpg'], 'ikon · lámparas')
    lamp2 = ('x', ['images/_thumbs/05-whippet-lamp.jpg'], 'ikon · lámparas')
    PL = []
    PL.append(dict(id='cielo', name='Cielo', lv='C', ring=C['sky'], sw=[C['sky'], C['cobalt'], C['butter'], W],
        why='Arrancar el cambio desde arriba: todas las fotos de cielo, una al lado de la otra, para que el feed entero se vea celeste aunque cada post tenga otro perro.',
        rules=['3 de cada 5 posts son cielo a sangre', 'Videos de cielo animado como reels fijados', 'Letra blanca sobre foto, nunca placa encima del cielo', 'Tarjetas solo en cobalto o manteca'],
        hls=[('Cielo', '09'), ('Correas', '84'), ('Collares', '45'), ('Talles', None), ('Envíos', None)],
        tiles=[('r', 'videos/cielo-01-borzoi.mp4', pick('01')), ('p', ['66', '83']), ('o', ['09'], 'mirá para arriba', ''),
               ('q', C['cobalt'], W, 'fu', 'el cielo también se pasea.', 'INU BY IKON · NUEVO'), ('r', 'videos/cielo-04-shiba-avion.mp4', pick('08')), ('p', ['10'], 'c'),
               ('p', ['11']), ('o', ['15'], 'saltá<br>la cuadra', ''), ('r', 'videos/cielo-05-samoyedo.mp4', pick('14', '16')),
               ('r', 'videos/reel-05-mira-para-arriba.mp4', pick('47', '12')), ('l', C['butter'], C['cobalt'], 'C'), ('p', ['13', '16']), ('p', ['48', '16']), lamp, lamp2]))
    PL.append(dict(id='byn', name='Blanco y negro', lv='A', ring=C['red'], sw=['#0B0B0B', '#F2F2F2', '#E41614', C['cobalt'], C['lime']],
        why='El feed en gris y el producto como único color. Se reconoce desde la grilla: un punto de color por foto, siempre en el cuello del perro.',
        rules=['Fotos 59-62: perro en blanco y negro, collar en color', 'Tipografía condensada (Anton) en el color del collar', 'Tarjetas negras o blancas, nunca de color entero', 'Un reel por fila'],
        hls=[('Rojo', '59'), ('Cobalto', '60'), ('Lima', '61'), ('Naranja', '62'), ('Talles', None)],
        tiles=[('p', ['59']), ('q', '#0B0B0B', '#E41614', 'an', 'todo gris.<br>menos el collar.', 'INU BY IKON'), ('r', 'videos/anim-06-sheepdog-stack.mp4', poster('anim-06-sheepdog-stack')),
               ('o', ['60'], 'UN SOLO<br>COLOR.', '--hf:Anton;--ht:uppercase'), ('p', ['61']), ('q', '#F2F2F2', '#0B0B0B', 'an', 'rojo<br>la boca', '$24.000 · 6 CUOTAS'),
               ('p', ['62'], 'c'), ('l', '#0B0B0B', W, 'A'), ('p', ['59', '60']), ('q', '#0B0B0B', W, 'an', 'un color<br>por perro.', 'ELEGÍ EL TUYO'),
               ('o', ['62', '61'], 'NARANJA<br>MECÁNICA.', '--hf:Anton;--ht:uppercase'), ('p', ['60', '61']), lamp, lamp2, ('x', ['images/_thumbs/41-product-leashes-white.jpg'], 'ikon · primer adelanto')]))
    PL.append(dict(id='gente', name='Gente que hace', lv='B', ring=C['plum'], sw=[C['plum'], C['cream'], C['butter'], C['tang']],
        why='ikon ya le habla a gente que diseña y fabrica. La serie de talleres hace el puente: los mismos seguidores, ahora con perro.',
        rules=['Un taller por post, con nombre y barrio', 'Carrusel con 3 fotos del mismo taller', 'Tarjetas ciruela con cita del protagonista', 'Reels de mujeres y perros'],
        hls=[('Talleres', '17'), ('Gente', '18'), ('Buzo', '80'), ('Kit', '53'), ('Envíos', None)],
        tiles=[('o', ['17'], 'oficio, con<br>perro abajo', ''), ('p', ['18'], 'c'), ('r', 'videos/reel-02-mujeres-y-perros.mp4', poster('reel-02-mujeres-y-perros')),
               ('q', C['plum'], W, '', '“Ella elige el color. Yo elijo el esmalte.”', 'PAULA · CERAMISTA · CHACARITA'), ('p', ['20']), ('p', ['21'], 'c'),
               ('p', ['22']), ('o', ['23'], 'cocina<br>con guardia', ''), ('r', 'videos/anim-17-mujer-bernes.mp4', poster('anim-17-mujer-bernes')),
               ('p', ['24']), ('q', C['butter'], C['plum'], 'ba', 'doce talleres, doce perros.', 'SERIE 01 · GENTE QUE HACE'), ('p', ['25']),
               ('p', ['26']), ('p', ['27']), lamp]))
    PL.append(dict(id='correa', name='Desde la correa', lv='D', ring=C['pink'], sw=[C['pink'], C['butter'], '#111', C['cream']],
        why='El punto de vista del dueño: la mano, la soga y el perro adelante. El que mira el feed se pone la correa sin darse cuenta.',
        rules=['POV en primera persona (63-65, 39)', 'Reel a la altura del perro, fijado', 'Textos en segunda persona: "tu vista", "vos sostenés"', 'Tarjetas rosa con letra negra'],
        hls=[('Paseos', '63'), ('Largos', '84'), ('Playa', '65'), ('Manos', '46'), ('FAQ', None)],
        tiles=[('r', 'videos/cielo-06-pov-loma.mp4', pick('64')), ('o', ['63', '39'], 'esta vista<br>es tuya', ''), ('p', ['64', '52']),
               ('q', C['pink'], K, 'ba', 'vos sostenés, él guía.', 'CORREA DE SOGA · $54.000'), ('p', ['65', '51'], 'c'), ('p', ['84', '44']),
               ('p', ['39', '63']), ('r', 'videos/01-runner-hands-free.mp4', pick('images/_thumbs/03-pov-pink-leash.jpg')), ('o', ['46', '44'], 'manos<br>libres', ''),
               ('l', C['butter'], K, 'D'), ('p', ['50', '06']), ('p', ['images/_thumbs/03-pov-pink-leash.jpg']), ('p', ['52', '05']), lamp, lamp2]))
    PL.append(dict(id='calle', name='Color en la calle', lv='B', ring=C['tang'], sw=[C['red'], C['emerald'], C['cobalt'], C['butter'], C['pink']],
        why='Paredes de colores de Buenos Aires. Cada post con un barrio y un color; en la grilla queda un mosaico de fachadas.',
        rules=['Paredes 29-36, siempre con nombre de barrio', 'Placas del color opuesto a la pared', 'Diorama animado como reel', 'Bagel para los barrios'],
        hls=[('Barrios', '32'), ('Rojo', '29'), ('Verde', '30'), ('Azulejo', '31'), ('Envíos', None)],
        tiles=[('p', ['29']), ('o', ['30'], 'Palermo', ''), ('r', 'videos/anim-31-diorama.mp4', poster('anim-31-diorama')),
               ('q', C['cobalt'], C['butter'], 'ba', 'el barrio pone la pared.', 'DIEZ BARRIOS · DIEZ COLORES'), ('p', ['31'], 'c'), ('o', ['32'], 'La Boca', ''),
               ('p', ['33', '29']), ('p', ['34', '30']), ('r', 'videos/anim-20-salchicha-corre.mp4', poster('anim-20-salchicha-corre')),
               ('o', ['35', '31'], 'Recoleta', ''), ('q', C['pink'], W, 'ba', '¿cuál es tu barrio?', 'COMENTÁ Y TE DECIMOS TU COLOR'), ('p', ['36', '32']),
               lamp, ('x', ['images/_thumbs/41-product-leashes-white.jpg'], 'ikon · primer adelanto'), lamp2]))
    PL.append(dict(id='mix', name='Mix lanzamiento', lv='A', ring=C['cobalt'], sw=[C['cobalt'], C['butter'], C['pink'], C['tang'], C['lime']],
        why='Las primeras 15 publicaciones del lanzamiento: anuncio, producto, cielo, blanco y negro, talleres y precio. Un poco de cada serie para medir cuál funciona.',
        rules=['Post 1: anuncio con logo', 'Un reel de cielo animado cada tres posts', 'Precio y cuotas en una tarjeta fija', 'Debajo, las lámparas de siempre'],
        hls=[('Nuevo', None), ('Correas', '84'), ('Cielo', '01'), ('Gente', '18'), ('Kit', '53')],
        tiles=[('l', C['cobalt'], W, 'A'), ('r', 'videos/cielo-03-tres-asoman.mp4', pick('07')), ('o', ['57', '58', '56'], 'con nombre<br>y apellido', ''),
               ('p', ['59']), ('q', C['butter'], K, 'ba', 'correa $54.000<br>collar $24.000<br>kit $74.900', '6 CUOTAS SIN INTERÉS'), ('p', ['02'], 'c'),
               ('r', 'videos/cielo-02-salchicha.mp4', pick('02', '05')), ('p', ['20']), ('o', ['63', '39'], 'tu vista', ''),
               ('p', ['45', '44']), ('q', C['pink'], W, '', '“De las lámparas a la soga: mismo taller, otro bicho.”', 'IKON · 10 AÑOS'), ('p', ['31']),
               ('r', 'videos/cielo-01-borzoi.mp4', pick('01')), lamp, lamp2]))
    return PL

def build_feeds():
    global PFX
    PFX = ''
    PL = feeds()
    secs, menu = [], []
    for i, pl in enumerate(PL, 1):
        tiles = [x for x in (tile(t, pl['lv']) for t in pl['tiles']) if x][:15]
        while len(tiles) % 3:
            tiles.pop()
        hls = ''
        for n, c in pl['hls']:
            p = pick(c) if c else None
            inner = f'<img src="{P(p)}" alt="" loading="lazy">' if p else f'<b style="background:{pl["ring"]};color:#fff">{n[0]}</b>'
            hls += f'<span class="hl"><i>{inner}</i>{n}</span>'
        menu.append(f'<a href="#{pl["id"]}">{i:02d} {pl["name"]}</a>')
        sw = ''.join(f'<i style="background:{c};outline:1px solid #DCDCE2"></i>' for c in pl['sw'])
        rules = ''.join(f'<li>{r}</li>' for r in pl['rules'])
        secs.append(f'<section class="plan" id="{pl["id"]}"><div class="why"><span class="no">PLAN {i:02d} · LOGO {LOGO_NAMES[pl["lv"]].upper()}</span><h2>{pl["name"]}</h2>'
                    f'<p>{pl["why"]}</p><div class="sw">{sw}</div><ul>{rules}</ul></div>'
                    f'<div class="ig" style="--ring:{pl["ring"]}"><div class="bar">ikonlamps<span><i></i><i></i></span></div>'
                    f'<div class="pr"><div class="av">ikon</div><div><div class="nm"><b>ikonlamps</b><em class="f">Siguiendo</em><em>Mensaje</em></div>'
                    f'<div class="st"><span><b>{218 + len(tiles)}</b> publicaciones</span><span><b>49,2 mil</b> seguidores</span><span><b>612</b> seguidos</span></div></div></div>'
                    f'<div class="bio"><b>ikon · INU by ikon</b><i>Diseño y fabricación · Buenos Aires</i>Lámparas desde 2015. <u>Ahora también INU</u>: correas y collares de soga de escalada para tu perro. 🐾 6 cuotas.<a>ikonlamps.com/inu</a></div>'
                    f'<div class="hls">{hls}</div><div class="tabs"><span>Publicaciones</span><span>Reels</span><span>Etiquetadas</span></div>'
                    f'<div class="grid">{"".join(tiles)}</div></div></section>')
    page = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Feeds de Instagram v002</title><meta name="robots" content="noindex">
{FONTS}<style>{FEED_CSS}{LOGO_CSS}</style></head><body>
<section class="top">{logo('A', 'clamp(1.8rem,3vw,2.6rem)', '#111')}
<h1>feeds de instagram, <em>en grande</em></h1>
<p>Seis planes para que el Instagram de ikon (49 mil seguidores) pase de lámparas a INU sin perder a nadie. Cada plan muestra el perfil completo: foto, bio, historias destacadas y las primeras 15 publicaciones, con fotos, posts con letra blanca, tarjetas de frases y reels que se reproducen solos. Abajo de todo quedan las lámparas de siempre. Volver a <a href="feeds-v001.html">feeds v001</a> · <a href="heroes-v003.html">heroes v003</a> · <a href="store-v3/index.html">tiendas v3</a>.</p></section>
<nav class="menu">{''.join(menu)}</nav>
{''.join(secs)}
<div style="height:6rem"></div>
<script>(function(){{var rm=matchMedia('(prefers-reduced-motion: reduce)');document.querySelectorAll('video').forEach(function(v){{if(rm.matches){{v.pause()}}else{{v.play&&v.play().catch(function(){{}})}}}})}})();</script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    (ROOT / 'feeds-v002.html').write_text(page)
    print(f'feeds-v002.html  {len(PL)} plans')

if __name__ == '__main__':
    have = [n for n in NAMES if (F3 / f'{n}.png').exists() or (F3 / f'{n}.jpg').exists()]
    print(f'{len(have)}/{len(NAMES)} photos in fotos-v3')
    for n in have:
        ensure_thumb(n)
    build_heroes()
    build_stores()
    build_feeds()
