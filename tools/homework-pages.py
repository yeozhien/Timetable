"""Makes the homework pages of the other classes from the one in 3f/. Run from the top folder after changing 3f/."""
import os, shutil
from PIL import Image, ImageDraw, ImageFont

PAGES = [('3C', '3C Physics', 'Physics rep'), ('1R2', '1R2 Science', 'Science rep'), ('1U4', '1U4 Science', 'Science rep')]
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'

for name, title, rep in PAGES:
    folder = name.lower()
    os.makedirs(folder, exist_ok=True)
    for f in ('index.html', 'manifest.webmanifest', 'sw.js'):
        text = open('3f/' + f, encoding='utf-8').read()
        text = text.replace('3F Chemistry', title).replace("CLASS='3F'", f"CLASS='{name}'").replace("REP='Chem rep'", f"REP='{rep}'").replace('homework-3f-', f'homework-{folder}-')
        assert '3F' not in text and 'Chem' not in text, (name, f)
        open(f'{folder}/{f}', 'w', encoding='utf-8').write(text)
    for f in ('apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'maskable-512.png'):
        im = Image.open('3f/' + f).convert('RGB')
        k, back = im.width / 512, im.getpixel((im.width // 2, im.width // 12))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, im.width, int(im.height * .56)], fill=back)
        size = 300
        while d.textlength(name, font=ImageFont.truetype(FONT, int(size * k))) > 280 * k: size -= 4
        d.text((im.width / 2, 185 * k), name, font=ImageFont.truetype(FONT, int(size * k)), fill='#ffffff', anchor='mm')
        im.save(f'{folder}/{f}')
