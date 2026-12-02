"""Cositas Lindas Co. · media from the supplier's listing (Alibaba, Shenzhen Smarti-Tech, fan model F17), 2026-12-02.
The listing video carries English captions; each clip below is a crop/segment of it where no caption shows.
Run: python3 brands/cositas-lindas-co/build_media.py"""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '_src', 'alibaba', 'video-01.mp4')
OUT = os.path.join(HERE, 'media', 'clips')
# name: (start, duration, crop w:h:x:y on the 1280x720 source)
CLIPS = {
    'living': (0.1, 5.6, '840:720:0:0'),        # woman on the sofa + fan, caption is top right
    'tilt': (6.1, 3.6, '820:720:460:0'),         # hand tilts the head, caption bottom left
    'press': (9.95, 4.9, '720:720:560:0'),       # finger on the red key, caption top left
    'desk': (20.9, 1.0, '1280:720:0:0'),          # fan on the desk, clean until 22 s
    'keys': (26.25, 3.2, '720:720:520:0'),       # the keys, caption bottom left
    'sleep': (29.6, 3.8, '700:700:580:0'),       # night table, caption bottom left
    'grille': (33.6, 4.5, '720:480:480:240'),    # grille comes off, caption top left
    'macro': (42.5, 2.0, '760:720:0:0'),          # macro of the keys, caption bottom right
}
for n, (ss, t, crop) in CLIPS.items():
    o = os.path.join(OUT, f'{n}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-ss', str(ss), '-t', str(t), '-an', '-vf', f'crop={crop},scale=trunc(min(iw\\,900)/2)*2:-2',
                    '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.3', '-i', o, '-frames:v', '1', '-q:v', '3', o.replace('.mp4', '.jpg')], check=True)
    print('ok', n)
