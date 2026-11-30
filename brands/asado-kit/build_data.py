"""Scans ./images and ./videos and writes data.js for caso-asado-v001.html.
Run from anywhere: python3 build_data.py"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def scan(folder, exts):
    path = os.path.join(HERE, folder)
    if not os.path.isdir(path):
        return []
    names = sorted(
        n for n in os.listdir(path)
        if not n.startswith(('.', '_')) and n.lower().endswith(exts)
        and os.path.isfile(os.path.join(path, n))
    )
    items = []
    for n in names:
        stem = os.path.splitext(n)[0]
        label = stem.lstrip('0123456789').strip('-_ ').replace('-', ' ').replace('_', ' ')
        items.append({'src': folder + '/' + n, 'label': label or stem})
    return items


data = {
    'images': scan('images', ('.png', '.jpg', '.jpeg')),
    'videos': scan('videos', ('.mp4',)),
}
with open(os.path.join(HERE, 'data.js'), 'w', encoding='utf-8') as f:
    f.write('window.CASE = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
print('data.js:', len(data['images']), 'images,', len(data['videos']), 'videos')
