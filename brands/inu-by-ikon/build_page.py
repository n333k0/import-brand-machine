"""Builds directions-v003.html from images/ and videos/. Run: python3 build_page.py"""
import glob, os, re
from PIL import Image
LIGHT_BG = {'85','86','80','82','83','60','57','59','66','68','71','72','73','63','06','12','13','14','18','31','36','37','47','52','53','55','03','05','08','51'}  # white lockup
sections = [('Photo shoots', 'Dogs in the studio, one solid color each', ['01','06','10','14','15','17','18','31','32','33','34','35','36','37','38','61','62','63','64','65','66','67','68','69','70','71','72','73','74','75','76','77','78','79','80','81','82','83','84','85','86','87','88']),
            ('Product', 'Leashes, collars and harnesses on their own', ['04','41','42','43','44','45','40','92','46','47','48','49','50']),
            ('Situations', 'Out in Buenos Aires', ['03','05','08','39','51','52','53','54','55','56','57','58','59','60','90','91'])]
fs = {os.path.basename(f)[:2]: f for f in sorted(glob.glob('images/*.png'))}
import json
TONE = json.load(open('images/_logo-tone.json')) if os.path.exists('images/_logo-tone.json') else {}
def lock(): return '<div class="lock"><span class="inu">INU</span><span class="by">BY</span><img class="ik" src="logo/logo-ikon.svg" alt="ikon"></div>'
body = ''
vids = sorted(glob.glob('videos/*.mp4'))
if vids:
    body += '<section><h2>Videos <span>Test clips, MAGI-2, AI-generated</span></h2><div class="grid vid">'
    for v in vids:
        name = os.path.basename(v)[3:-4].replace('-', ' ')
        body += f'<figure><video src="{v}" controls playsinline preload="metadata"></video><figcaption><b>{name}</b></figcaption></figure>'
    body += '</div></section>'
for title, sub, keys in sections:
    keys = [k for k in keys if k in fs]
    body += f'<section><h2>{title} <span>{sub} · {len(keys)}</span></h2><div class="grid">'
    for k in keys:
        f = fs[k]; label = os.path.basename(f)[3:-4].replace('-', ' ')
        tone = TONE.get(os.path.basename(f), 'light' if k in LIGHT_BG else 'dark')
        thumb = f'images/_thumbs/{os.path.basename(f)[:-4]}.jpg'
        os.makedirs('images/_thumbs', exist_ok=True)
        if not os.path.exists(thumb):
            Image.open(f).convert('RGB').save(thumb, quality=86)
        body += f'<figure class="{tone}"><a href="{f}" target="_blank"><img class="ph" loading="lazy" src="{thumb}" alt="{label}"></a>{lock()}<figcaption><b>{k}</b><span>{label}</span></figcaption></figure>'
    body += '</div></section>'
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon — directions v003</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f3f3f5;color:#111;font-family:Poppins,sans-serif}}
header{{padding:4vw 3vw 1vw}}h1{{font-size:clamp(28px,4vw,64px);margin:0;font-weight:700;letter-spacing:-.02em;display:flex;align-items:baseline;gap:.35em;flex-wrap:wrap}}
h1 small{{font-size:.28em;font-weight:500;letter-spacing:.2em}}h1 img{{height:.62em;aspect-ratio:97.4/36;object-fit:none;object-position:-999em 0;background:currentColor;-webkit-mask:url(logo/logo-ikon.svg) center/contain no-repeat;mask:url(logo/logo-ikon.svg) center/contain no-repeat}}
p{{max-width:60ch;margin:.8em 0 0;font-size:15px;color:#444}}
section{{padding:2vw 3vw 1vw}}h2{{font-size:clamp(18px,1.6vw,26px);margin:0 0 1em;font-weight:700;display:flex;align-items:baseline;gap:1em;flex-wrap:wrap}}h2 span{{font-size:13px;font-weight:400;color:#666}}
.grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1vw}}
@media(max-width:900px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}section,header{{padding-left:16px;padding-right:16px}}}}
figure{{margin:0;position:relative;min-width:0;container-type:inline-size}}.ph,video{{width:100%;display:block;aspect-ratio:4/5;object-fit:cover;background:#ddd}}video{{aspect-ratio:auto;object-fit:contain}}
.lock{{position:absolute;left:50%;top:62.5cqw;transform:translate(calc(-50% + var(--ox,0em)),calc(-50% + var(--oy,0em)));display:flex;align-items:center;gap:.148em;font-size:11.4cqw;pointer-events:none;color:#111}}
header .lock{{position:static;transform:none;display:inline-flex;font-size:clamp(28px,4vw,64px)}}
.inu{{font-weight:700}}.by{{font-size:.36em;font-weight:500;letter-spacing:.16em;margin-right:-.057em}}.ik{{height:.7em;aspect-ratio:97.4/36;object-fit:none;object-position:-999em 0;background:currentColor;-webkit-mask:url(logo/logo-ikon.svg) center/contain no-repeat;mask:url(logo/logo-ikon.svg) center/contain no-repeat}}
.light .lock{{color:#fff}}
figcaption{{display:flex;justify-content:space-between;gap:1em;font-size:12px;padding:.7em 0 1.4em}}figcaption span{{color:#666;text-align:right}}
</style></head><body>
<header><h1>{lock()}</h1>
<p>Draft v003 · all dogs. Photo shoots, product and situations, with the first test videos. Click an image for full size.</p></header>
{body}<script src="../../hub/nav.js" defer></script></body></html>'''
open('directions-v003.html', 'w').write(html)
print('built', sum(len([k for k in s[2] if k in fs]) for s in sections), 'images,', len(vids), 'videos')
