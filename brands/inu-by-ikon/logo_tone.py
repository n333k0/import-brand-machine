"""Picks white or black for the centred INU lockup on each photo.
Measures only the pixels that sit under the letters (lockup mask at the centre, 50% of the
width, as on the pages) and keeps the colour that reaches 3:1 contrast on more of them.
Writes images/_logo-tone.json {filename: 'light' (white) | 'dark' (black)}."""
import glob, json, os
from PIL import Image, ImageOps
def rl(c):
    c=c/255; return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
lk=Image.open('logo/ref/inu-by-ikon-lockup.png').convert('L')
lk=lk.crop(ImageOps.invert(lk).getbbox()); MASK=ImageOps.invert(lk)
def score(path):
    im=Image.open(path).convert('RGB'); W=400; H=int(W*im.height/im.width); im=im.resize((W,H))
    m=MASK.resize((int(W*.5),int(W*.5*MASK.height/MASK.width)))
    x0,y0=(W-m.width)//2,(H-m.height)//2
    region=im.crop((x0,y0,x0+m.width,y0+m.height)); mp=list(m.getdata()); px=list(region.getdata())
    sel=[p for p,a in zip(px,mp) if a>128]
    Ls=[0.2126*rl(r)+0.7152*rl(g)+0.0722*rl(b) for r,g,b in sel]
    white=sum(1.05/(L+.05)>=3 for L in Ls)/len(Ls); black=sum((L+.05)/.05>=3 for L in Ls)/len(Ls)
    return white,black
out={}; report=[]
for f in sorted(glob.glob('images/*.png')):
    w,b=score(f); out[os.path.basename(f)]='light' if w>=b-0.10 else 'dark'
    report.append((os.path.basename(f)[:2],round(w,2),round(b,2)))
OVERRIDE={'63-sheepdog-stack-pink.png':'light'}  # owner asked for white, 2026-11-30
out.update(OVERRIDE)
json.dump(out,open('images/_logo-tone.json','w'),indent=0)
print('weak (both < .6):',[r for r in report if max(r[1],r[2])<.6])
print(sum(v=='light' for v in out.values()),'white of',len(out))
