"""Picks the lockup colour for each photo from the area where the centred logo sits.
Writes images/_logo-tone.json  {filename: 'light' (white logo) | 'dark' (black logo)}.
Rule: contrast of black and white text against the pixels in the logo band
(x 12-88%, y 40-60%), using WCAG relative luminance; ties go to white."""
import glob, json, os
from PIL import Image
def rl(c):
    c=c/255; return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def tone(path):
    im=Image.open(path).convert('RGB'); w,h=im.size
    band=im.crop((int(w*.12),int(h*.40),int(w*.88),int(h*.60))).resize((60,20))
    px=list(band.getdata())
    Ls=[0.2126*rl(r)+0.7152*rl(g)+0.0722*rl(b) for r,g,b in px]
    # share of pixels where each colour reaches 3:1
    white=sum((1.05)/(L+.05)>=3 for L in Ls)/len(Ls)
    black=sum((L+.05)/(.05)>=3 for L in Ls)/len(Ls)
    return 'dark' if black>white+0.25 else 'light'  # white unless black reads clearly better
out={os.path.basename(f):tone(f) for f in sorted(glob.glob('images/*.png'))}
OVERRIDE={'63-sheepdog-stack-pink.png':'light'}  # owner's call, 2026-11-30
out.update(OVERRIDE)
json.dump(out,open('images/_logo-tone.json','w'),indent=0)
for k in ['41-product-leashes-white.png','42-product-coil-butter.png','06-afghan-emerald.png','14-frenchie-red.png','01-borzoi-butter.png']:
    print(k,out.get(k))
print(sum(v=='light' for v in out.values()),'white of',len(out))
