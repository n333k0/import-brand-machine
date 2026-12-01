"""INU by ikon · brand-kit mockups drawn in HTML/CSS/SVG (no generated images):
wheatpaste wall, bus shelter, billboard, laptop with stickers, sticker sheet, tees, caps, tote,
bandana, shipping box, business cards, phone case. Each returns one HTML block.
The pieces printed on them come from g4.py, so the mockups show the real graphic system."""
from g4 import *  # noqa
import g4

CSS = """
.mk{container-type:inline-size;position:relative;overflow:hidden;border-radius:14px}
.mk-wall{aspect-ratio:16/9;background:#8f8b84;background-image:
 radial-gradient(circle at 20% 30%,rgba(255,255,255,.08) 0 1px,transparent 2px),radial-gradient(circle at 70% 60%,rgba(0,0,0,.08) 0 1px,transparent 2px),
 linear-gradient(180deg,#9b968e,#85817a);background-size:7px 7px,9px 9px,100% 100%}
.mk-wall .row{position:absolute;left:3cqw;right:3cqw;top:5cqw;bottom:9cqw;display:flex;gap:1.2cqw;align-items:stretch}
.mk-wall .pst{flex:1;position:relative;box-shadow:0 .5cqw 1.2cqw rgba(0,0,0,.28)}
.mk-wall .pst>.art{height:100%;aspect-ratio:auto}
.mk-wall .pst::after{content:"";position:absolute;inset:0;z-index:20;pointer-events:none;background:
 linear-gradient(100deg,rgba(255,255,255,.0) 30%,rgba(255,255,255,.18) 34%,rgba(255,255,255,0) 40%),
 linear-gradient(8deg,rgba(0,0,0,0) 60%,rgba(0,0,0,.08) 62%,rgba(0,0,0,0) 66%)}
.mk-wall .floor{position:absolute;left:0;right:0;bottom:0;height:7cqw;background:linear-gradient(#5d5953,#4a4741)}
.mk-shelter{aspect-ratio:16/10;background:linear-gradient(#cfd6dc 0 62%,#9aa0a6 62%)}
.mk-shelter .roof{position:absolute;left:8cqw;right:8cqw;top:6cqw;height:2.2cqw;background:#2b2d31;border-radius:.5cqw}
.mk-shelter .post{position:absolute;top:8cqw;bottom:10cqw;width:1.2cqw;background:#3a3d42}
.mk-shelter .box{position:absolute;right:13cqw;top:10cqw;width:30cqw;height:50cqw;background:#1d1f22;padding:1.2cqw;border-radius:.6cqw;box-shadow:0 0 4cqw rgba(255,255,240,.25)}
.mk-shelter .box .art{height:100%;aspect-ratio:auto;filter:brightness(1.06)}
.mk-shelter .glass{position:absolute;left:10cqw;top:10cqw;width:40cqw;height:46cqw;background:linear-gradient(115deg,rgba(255,255,255,.35),rgba(255,255,255,.08) 40%,rgba(255,255,255,.22));border:.5cqw solid #3a3d42}
.mk-shelter .bench{position:absolute;left:14cqw;width:30cqw;top:44cqw;height:1.6cqw;background:#3a3d42;border-radius:.4cqw}
.mk-shelter .curb{position:absolute;left:0;right:0;bottom:0;height:8cqw;background:#77797c}
.mk-bill{aspect-ratio:16/9;background:linear-gradient(#3d7fd0,#8cc4ee 70%,#cfe6f5)}
.mk-bill .cl{position:absolute;border-radius:50%;background:#fff;filter:blur(1.6cqw);opacity:.85}
.mk-bill .bb{position:absolute;left:14cqw;top:9cqw;width:64cqw;padding:0;border-radius:0;background:#e9e9e9;border:1.1cqw solid #e9e9e9;box-shadow:0 1cqw 2cqw rgba(0,0,0,.2);transform:perspective(160cqw) rotateY(-14deg)}
.mk-bill .bb .art{aspect-ratio:16/7}
.mk-bill .leg{position:absolute;bottom:0;width:2cqw;height:24cqw;background:#5c6066}
.mk-lap{aspect-ratio:16/10;background:#E9E4DA}
.mk-lap .lid{position:absolute;left:12cqw;right:12cqw;top:7cqw;bottom:9cqw;border-radius:2.6cqw;background:linear-gradient(145deg,#4a4c52,#2c2e33);box-shadow:0 2cqw 4cqw rgba(0,0,0,.25)}
.stk{position:absolute;z-index:2;filter:drop-shadow(0 0 0 #fff) drop-shadow(.35cqw 0 0 #fff) drop-shadow(-.35cqw 0 0 #fff) drop-shadow(0 .35cqw 0 #fff) drop-shadow(0 -.35cqw 0 #fff) drop-shadow(0 .5cqw .6cqw rgba(0,0,0,.25))}
.stk img{width:100%;height:auto;display:block}
.stk .lk{position:static!important}
.mk-sheet{aspect-ratio:4/5;background:#F6F1E7;border-radius:14px}
.mk-tee,.mk-cap,.mk-tote,.mk-band,.mk-box,.mk-card,.mk-phone{background:#ECE8E1}
.mk-tee{aspect-ratio:1}
.mk-tee svg.shape,.mk-cap svg.shape,.mk-tote svg.shape{position:absolute;inset:6cqw;width:88cqw;height:88cqw}
.mk-tee .print{position:absolute;left:35cqw;width:30cqw;top:30cqw}
.mk-cap{aspect-ratio:1}
.mk-cap .emb{position:absolute;left:50%;top:40cqw;transform:translate(-50%,-50%)}
.mk-tote{aspect-ratio:1}
.mk-tote .print{position:absolute;left:31cqw;width:38cqw;top:41cqw}
.mk-band{aspect-ratio:1}
.mk-box{aspect-ratio:1}
.mk-box .bx{position:absolute;left:14cqw;right:14cqw;top:20cqw;bottom:16cqw;background:#C99D6B;border-radius:1cqw;box-shadow:0 2cqw 3cqw rgba(0,0,0,.18)}
.mk-box .tape{position:absolute;left:0;right:0;top:42%;height:9cqw;background:#FF3EA5;display:flex;align-items:center;gap:4cqw;overflow:hidden;white-space:nowrap;font:600 2.4cqw/1 Poppins;color:#FBEAD0;letter-spacing:.1em;text-transform:uppercase}
.mk-card{aspect-ratio:1}
.mk-card .c{position:absolute;width:52cqw;aspect-ratio:85/55;border-radius:1.4cqw;box-shadow:0 1.4cqw 2.4cqw rgba(0,0,0,.18);overflow:hidden;container-type:inline-size}
.mk-phone{aspect-ratio:1}
.mk-phone .case{position:absolute;left:31cqw;top:8cqw;width:38cqw;height:80cqw;border-radius:6cqw;overflow:hidden;box-shadow:0 2cqw 4cqw rgba(0,0,0,.22)}
.mk-phone .case .art{height:100%;aspect-ratio:auto}
.mk-phone .cam{position:absolute;left:3cqw;top:3cqw;width:13cqw;height:13cqw;border-radius:3.2cqw;background:rgba(20,20,20,.88);z-index:9}
.mk-phone .cam i{position:absolute;width:4.4cqw;height:4.4cqw;border-radius:50%;background:#111;border:.6cqw solid #333}
"""


def wall(pieces):
    return f'<div class="mk mk-wall">' + '<div class="row">' + ''.join(f'<div class="pst" style="transform:rotate({r}deg)">{p}</div>' for p, r in pieces) + '</div><div class="floor"></div></div>'


def shelter(piece):
    return (f'<div class="mk mk-shelter"><div class="roof"></div><div class="post" style="left:10cqw"></div><div class="post" style="left:49cqw"></div>'
            f'<div class="glass"></div><div class="bench"></div><div class="box">{piece}</div><div class="curb"></div></div>')


def billboard(piece):
    cl = ''.join(f'<span class="cl" style="left:{x}cqw;top:{y}cqw;width:{w}cqw;height:{h}cqw"></span>' for x, y, w, h in
                 [(4, 6, 18, 6), (70, 4, 22, 7), (60, 30, 14, 4), (8, 40, 16, 5), (80, 44, 12, 4)])
    return (f'<div class="mk mk-bill">{cl}<div class="leg" style="left:30cqw"></div><div class="leg" style="left:60cqw"></div>'
            f'<div class="bb">{piece}</div></div>')


def sticker(inner, pos, rot=0, w=16):
    return f'<div class="stk" style="{pos};width:{w}cqw;transform:rotate({rot}deg)">{inner}</div>'


def stk_cut(k):
    return f'<img src="{g4.PRE}cutouts/{k}.webp" alt="">'


def stk_word(word, bg, ink, size=7):
    return f'<div class="g-round" style="background:{bg};color:{ink};font-size:{size}cqw;padding:1.2cqw 2.4cqw 1.8cqw;border-radius:99px;text-align:center;white-space:nowrap">{word}</div>'


def stk_badge(bc, bt, w=16):
    return f'<div style="position:relative;width:100%;aspect-ratio:1;container-type:inline-size">{badge(bc=bc, bt=bt, size=100, pos="left:0;top:0;")}</div>'


def stk_lock(color, bg, size=4.4):
    return f'<div style="background:{bg};padding:1.6cqw 2.8cqw;border-radius:1.6cqw">{lockup(color, size, "position:static")}</div>'


def laptop():
    s = (sticker(stk_cut('z1-doberman-rosa'), 'left:18cqw;top:12cqw', -8, 15) +
         sticker(stk_word('guau', '#FF3EA5', '#FBEAD0', 5), 'left:40cqw;top:14cqw', 6, 18) +
         sticker(stk_lock('#111', '#FBEAD0', 3.4), 'left:59cqw;top:12cqw', -4, 22) +
         sticker(stk_badge('#0E9F57', '#FBEAD0', 100), 'left:22cqw;top:44cqw', 0, 13) +
         sticker(stk_cut('62-byn-bulldog-naranja'), 'left:38cqw;top:40cqw', 7, 14) +
         sticker(f'<div style="color:#FFD43B">{star()}</div>', 'left:56cqw;top:38cqw', 12, 9) +
         sticker(stk_word('salimos', '#07399C', '#FF8FC0', 4.2), 'left:63cqw;top:52cqw', -10, 20) +
         sticker(stk_cut('z3-schnauzer-lima'), 'left:68cqw;top:28cqw', 10, 12) +
         sticker(f'<div style="color:#D7F264;background:#4A1332;border-radius:50%;padding:2cqw">{PAW}</div>', 'left:52cqw;top:60cqw', -14, 8))
    return f'<div class="mk mk-lap"><div class="lid">{""}</div>{s}</div>'


def sheet():
    s = (sticker(stk_lock('#FF3EA5', '#FBEAD0', 4.8), 'left:8cqw;top:6cqw', -3, 44) +
         sticker(stk_badge('#FF3EA5', '#FBEAD0', 100), 'left:60cqw;top:5cqw', 0, 30) +
         sticker(stk_cut('z1-doberman-rosa'), 'left:7cqw;top:26cqw', -6, 30) +
         sticker(stk_cut('z2-basset-cobalto'), 'left:39cqw;top:30cqw', 4, 26) +
         sticker(stk_cut('z3-schnauzer-lima'), 'left:68cqw;top:36cqw', -4, 24) +
         sticker(stk_word('guau', '#0E9F57', '#FBEAD0', 7), 'left:8cqw;top:72cqw', -6, 30) +
         sticker(stk_word('ey!', '#FFF04D', '#6B3A2E', 7), 'left:44cqw;top:70cqw', 8, 18) +
         sticker(f'<div style="color:#FF8FC0">{star()}</div>', 'left:68cqw;top:68cqw', 12, 16) +
         sticker(f'<div style="color:#07399C;background:#FF8FC0;border-radius:50%;padding:3cqw">{PAW}</div>', 'left:84cqw;top:74cqw', -10, 11) +
         sticker(stk_lock('#FBEAD0', '#07399C', 3.6), 'left:12cqw;top:88cqw', 2, 36))
    return f'<div class="mk mk-sheet">{s}</div>'


TEE = ('<svg class="shape" viewBox="0 0 300 300" aria-hidden="true"><path fill="{c}" d="M104 22 L58 38 L10 84 L44 124 L72 104 L72 290 L228 290 L228 104 L256 124 L290 84 L242 38 L196 22 '
       'C188 42 170 52 150 52 C130 52 112 42 104 22Z"/><path d="M104 22 C112 42 130 52 150 52 C170 52 188 42 196 22" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="3"/>'
       '<path d="M72 104 L72 290 M228 104 L228 290" stroke="rgba(0,0,0,.06)" stroke-width="2"/></svg>')


def tee(color, print_html, top=30, w=30):
    return f'<div class="mk mk-tee">{TEE.format(c=color)}<div class="print" style="top:{top}cqw;left:{50 - w / 2}cqw;width:{w}cqw;container-type:inline-size">{print_html}</div></div>'


CAP = ('<svg class="shape" viewBox="0 0 300 300" aria-hidden="true"><path fill="{c}" d="M62 196 C58 108 104 70 150 70 C196 70 242 108 238 196Z"/>'
       '<path d="M150 70 C140 110 138 150 140 196 M150 70 C162 110 166 150 164 196" stroke="rgba(0,0,0,.12)" stroke-width="2.5" fill="none"/>'
       '<circle cx="150" cy="72" r="6" fill="{c}" stroke="rgba(0,0,0,.18)" stroke-width="2"/>'
       '<path fill="{b}" d="M40 196 C90 182 210 182 260 196 C276 214 252 236 150 232 C48 236 24 214 40 196Z"/></svg>')


def cap(color, brim, emb):
    return f'<div class="mk mk-cap">{CAP.format(c=color, b=brim)}<div class="emb">{emb}</div></div>'


TOTE = ('<svg class="shape" viewBox="0 0 300 300" aria-hidden="true"><path d="M110 96 C110 30 190 30 190 96" fill="none" stroke="{c}" stroke-width="12"/>'
        '<path d="M118 96 C118 44 182 44 182 96" fill="none" stroke="rgba(0,0,0,.12)" stroke-width="2"/>'
        '<rect x="60" y="92" width="180" height="196" rx="4" fill="{c}"/></svg>')


def tote(color, print_html):
    return f'<div class="mk mk-tote">{TOTE.format(c=color)}<div class="print" style="container-type:inline-size">{print_html}</div></div>'


def bandana(bg, ink):
    paws = ''.join(f'<span style="position:absolute;left:{x}cqw;top:{y}cqw;width:6cqw;height:6cqw;color:{ink};transform:rotate({r}deg)">{PAW}</span>'
                   for x, y, r in [(24, 18, 10), (40, 14, -12), (56, 18, 8), (70, 14, -6), (32, 30, -8), (48, 28, 14), (64, 30, -10), (42, 42, 6), (56, 42, -14)])
    return (f'<div class="mk mk-band"><div style="position:absolute;left:12cqw;right:12cqw;top:10cqw;bottom:20cqw;background:{bg};clip-path:polygon(0 0,100% 0,50% 100%)">'
            f'</div>{paws}{lockup(ink, 3.6, "left:50%;top:56cqw;transform:translateX(-50%)")}</div>')


def box():
    tape = ''.join('<span>INU BY IKON · SALIMOS ·</span>' for _ in range(6))
    return (f'<div class="mk mk-box"><div class="bx"><div class="tape">{tape}</div>'
            f'{lockup("#111", 4.4, "left:8cqw;top:8cqw")}{badge(bc="#111", bt="#C99D6B", size=18, pos="right:6cqw;bottom:6cqw;")}</div></div>')


def cards():
    f = (f'<div class="c" style="left:8cqw;top:14cqw;background:#FF3EA5;transform:rotate(-6deg)">'
         f'<div class="g-round" style="position:absolute;left:6cqw;top:4cqw;font-size:30cqw;color:#FBEAD0">guau</div>'
         f'{lockup("#FBEAD0", 7, "left:6cqw;bottom:7cqw")}</div>')
    b = (f'<div class="c" style="right:8cqw;bottom:14cqw;background:#FBEAD0;transform:rotate(4deg)">'
         f'<div style="position:absolute;left:7cqw;top:8cqw;font:600 5cqw/1.2 Poppins;color:#111">ikon · INU<br><span style="font-weight:400">Diseño y fabricación<br>Buenos Aires</span></div>'
         f'<div style="position:absolute;left:7cqw;bottom:8cqw;font:500 4.4cqw/1.3 Poppins;color:#FF3EA5">@ikonlamps</div>'
         f'<div style="position:absolute;right:-6cqw;bottom:-10cqw;width:44cqw;color:#FF3EA5">{PAW}</div></div>')
    return f'<div class="mk mk-card">{f}{b}</div>'


def phone(piece):
    return (f'<div class="mk mk-phone"><div class="case">{piece}<div class="cam"><i style="left:1.6cqw;top:1.6cqw"></i>'
            f'<i style="left:7cqw;top:1.6cqw"></i><i style="left:1.6cqw;top:7cqw"></i></div></div></div>')
