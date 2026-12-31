"""Makes the homework pages of the other classes from the one in 3f/, and puts in the drawings for each subject.
Run from the top folder after changing 3f/."""
import os, re
from PIL import Image, ImageDraw, ImageFont

# Each drawing is 24 by 24
FLASK = '<path d="M9 2h6v1.800h-1V9l6 10.200A1.900 1.900 0 0 1 18.300 22H5.700A1.900 1.900 0 0 1 4 19.200L10 9V3.800H9z" fill="#e6f2fb" stroke="#5b7da6" stroke-width="1.200" stroke-linejoin="round"/><path d="M7.300 15h9.400l2.300 4a1.300 1.300 0 0 1-1.100 2H6.100A1.300 1.300 0 0 1 5 19z" fill="#8b5cf6"/><g fill="#d9c9ff"><circle cx="10" cy="18.500" r="1.100"/><circle cx="13.500" cy="17" r=".8"/></g><circle cx="12.300" cy="12" r=".9" fill="#8b5cf6"/>'
ATOM = '<g fill="none" stroke="#2f7dd1" stroke-width="1.400"><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/></g><circle cx="12" cy="12" r="2.300" fill="#e5484d"/><g fill="#f5a524"><circle cx="2.600" cy="11" r="1.500"/><circle cx="17.500" cy="4" r="1.500"/><circle cx="16" cy="20.500" r="1.500"/></g>'
DRAWINGS = {
    'Chemistry': [FLASK,
        '<path d="M8.500 2.500h7M9.500 2.500v15.500a2.500 2.500 0 0 0 5 0V2.500" fill="#e6f2fb" stroke="#5b7da6" stroke-width="1.300" stroke-linecap="round"/><path d="M10.200 10h3.600v8a1.800 1.800 0 0 1-3.600 0z" fill="#22a06b"/><circle cx="12" cy="13" r=".8" fill="#c8f5dd"/><circle cx="12.500" cy="7.500" r=".8" fill="#22a06b"/>',
        '<g stroke="#64748b" stroke-width="1.800"><path d="M12 11L5.500 16.500M12 11l7 5M12 11V4.500"/></g><circle cx="12" cy="11.500" r="4.300" fill="#e5484d"/><circle cx="5" cy="17.500" r="3" fill="#4a8fd6"/><circle cx="19" cy="17.500" r="3" fill="#4a8fd6"/><circle cx="12" cy="4" r="2.300" fill="#f5a524"/><circle cx="10.600" cy="10" r="1.100" fill="#ffc2c0"/>',
        '<path d="M12 1.500c3 3 4 4.700 4 6.700a4 4 0 0 1-8 0c0-2 1.500-3.200 4-6.700z" fill="#f08a24"/><path d="M12 5.500c1.400 1.500 1.800 2.300 1.800 3.200a1.800 1.800 0 0 1-3.600 0c0-1 .8-1.700 1.800-3.200z" fill="#ffd84d"/><path d="M10.500 12h3v7h-3z" fill="#94a3b8"/><path d="M13.500 16h6.500" stroke="#c2410c" stroke-width="1.700" stroke-linecap="round"/><path d="M6 19h12l1.500 3h-15z" fill="#475569"/>',
        '<path d="M4 3h15.500l-1.500 2v14.500A2.500 2.500 0 0 1 15.500 22h-7A2.500 2.500 0 0 1 6 19.500V5z" fill="#e6f2fb" stroke="#5b7da6" stroke-width="1.200" stroke-linejoin="round"/><path d="M7 12q2.500-1.500 5 0t5 0v7.300a1.700 1.700 0 0 1-1.700 1.700H8.700A1.700 1.700 0 0 1 7 19.300z" fill="#38a3e0"/><path d="M14.500 7.500h2.500M14.500 10h2.500" stroke="#5b7da6" stroke-width="1"/>',
        '<path d="M12 2.500l8.200 4.750v9.500L12 21.500l-8.200-4.750v-9.500z" fill="#fff4d6" stroke="#b7791f" stroke-width="1.500" stroke-linejoin="round"/><circle cx="12" cy="12" r="4.600" fill="none" stroke="#b7791f" stroke-width="1.400"/>'],
    'Physics': [
        '<path d="M3.500 3h5.500v9a3 3 0 0 0 6 0V3h5.500v9a8.500 8.500 0 0 1-17 0z" fill="#e5484d"/><path d="M3.500 3h5.500v4H3.500zM15 3h5.500v4H15z" fill="#dbe3ec" stroke="#94a3b8" stroke-width=".5"/>',
        '<path d="M12 1.500a7 7 0 0 0-4 12.700c.8.6 1.200 1.500 1.200 2.500h5.600c0-1 .4-1.900 1.200-2.500a7 7 0 0 0-4-12.700z" fill="#ffd84d" stroke="#c9900c" stroke-width="1"/><path d="M10 9.500l2 2 2-2M12 11.500v5" fill="none" stroke="#c9900c" stroke-width="1.100"/><path d="M9.200 17.500h5.600v2H9.200zM10 20.300h4v1.700h-4z" fill="#64748b"/>',
        ATOM,
        '<path d="M5 2h14" stroke="#475569" stroke-width="2" stroke-linecap="round"/><path d="M12 2v1.500l4 1.300-8 2.400 8 2.400-8 2.400 4 1.300V15" fill="none" stroke="#4a8fd6" stroke-width="1.500" stroke-linejoin="round"/><rect x="7" y="15" width="10" height="7" rx="1.500" fill="#8b5cf6"/><path d="M9.500 18.500h5" stroke="#e4dafe" stroke-width="1.300" stroke-linecap="round"/>',
        '<path d="M1 14l7.500-2" stroke="#94a3b8" stroke-width="1.500"/><path d="M12 4l7.500 14h-15z" fill="#d8ecfb" stroke="#5b9bd1" stroke-width="1.200" stroke-linejoin="round"/><g fill="none" stroke-width="1.400"><path d="M15.500 10.500L23 12" stroke="#e5484d"/><path d="M16.200 11.900L23 14.300" stroke="#f5a524"/><path d="M17 13.300l6 3.300" stroke="#22a06b"/><path d="M17.700 14.700L23 19" stroke="#6d4fd8"/></g>',
        '<circle cx="12" cy="12" r="10" fill="#fff" stroke="#475569" stroke-width="1.500"/><path d="M5.500 12.500a6.500 6.500 0 0 1 13 0" fill="none" stroke="#94a3b8" stroke-width="1.500" stroke-dasharray="1.300 1.250"/><path d="M12 15l3.700-6" stroke="#e5484d" stroke-width="1.500" stroke-linecap="round"/><circle cx="12" cy="15" r="1.500" fill="#475569"/><path d="M9.500 19h5" stroke="#2f7dd1" stroke-width="1.600" stroke-linecap="round"/>'],
    'Science': [
        '<path d="M9 2.500l3.600-1.300 3.400 9.500-3.600 1.300z" fill="#4a8fd6"/><path d="M8.300 4.300l5-1.800" stroke="#24507f" stroke-width="1.500"/><path d="M12.200 12.500l3-1.100.6 1.800-3 1.100z" fill="#24507f"/><path d="M15.500 6.500a7 7 0 0 1 1 12.500" fill="none" stroke="#475569" stroke-width="2.200"/><path d="M6.500 16h8" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><path d="M4.500 19h15a1.500 1.500 0 0 1 1.500 1.500V22H3v-1.500A1.500 1.500 0 0 1 4.500 19z" fill="#475569"/>',
        '<path d="M21 3C10 2.500 3 7 4 15.500c.3 2.500 2 4 4.500 4C17 19.500 21.500 13 21 3z" fill="#4caf60"/><path d="M2.500 22C6 15 11 10.500 17 7M9 14.500V10M12.500 11.500h4" fill="none" stroke="#d6f5dc" stroke-width="1.300" stroke-linecap="round"/><path d="M2.500 22l2.500-4" stroke="#2e7d3f" stroke-width="1.600" stroke-linecap="round"/>',
        FLASK,
        '<path d="M15 15l6.500 6.500" stroke="#b7791f" stroke-width="3.200" stroke-linecap="round"/><circle cx="9.500" cy="9.500" r="7.300" fill="#d8ecfb" stroke="#475569" stroke-width="1.800"/><path d="M5.500 9.500a4 4 0 0 1 4-4" fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round"/>',
        '<circle cx="12" cy="12" r="6.500" fill="#f5a524"/><path d="M6.200 9.500h11.300M6 13.500h9" stroke="#d97b0c" stroke-width="1.300"/><path d="M6 14.500c-3.500 2-5 3.600-4.400 4.500 1 1.400 6.300-.4 12-4S23.500 7 22.500 5.500c-.6-1-2.900-.5-6 .8" fill="none" stroke="#7c6bd6" stroke-width="1.600" stroke-linecap="round"/>',
        '<g stroke="#94a3b8" stroke-width="1.300"><path d="M8.500 4h7M9 8.500h6M9 15.500h6M8.500 20h7"/></g><path d="M7.500 1.500c0 6 9 6.500 9 10.500s-9 4.500-9 10.500" fill="none" stroke="#e5484d" stroke-width="1.900" stroke-linecap="round"/><path d="M16.500 1.500c0 6-9 6.500-9 10.500s9 4.500 9 10.500" fill="none" stroke="#2f7dd1" stroke-width="1.900" stroke-linecap="round"/>'],
}


def decorate(text, title):
    subject = title.split()[1]
    art = [re.sub(r'(\.\d)00\b', r'\1', d) for d in DRAWINGS[subject]]
    row = ''.join(f'<svg viewBox="0 0 24 24">{d}</svg>' for d in art)
    spots = [(20, 18, -12), (108, 34, 10), (200, 14, -6), (64, 104, 14), (150, 114, -10), (222, 98, 8)]
    tile = '<svg xmlns="http://www.w3.org/2000/svg" width="264" height="176">' + ''.join(f'<g transform="translate({x} {y}) rotate({a} 18 18) scale(1.5)">{d}</g>' for d, (x, y, a) in zip(art, spots)) + '</svg>'
    uri = 'url("data:image/svg+xml,' + tile.replace('"', "'").replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'
    text = re.sub(r'<!--art-->.*?<!--/art-->', lambda m: f'<!--art-->{row}<!--/art-->', text, flags=re.S)
    return re.sub(r'/\*pattern\*/.*?/\*end\*/', lambda m: f'/*pattern*/{uri}/*end*/', text, flags=re.S)


PAGES = [('3C', '3C Physics', 'Physics rep'), ('1R2', '1R2 Science', 'Science rep'), ('1U4', '1U4 Science', 'Science rep')]
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'

for name, title, rep in PAGES:
    folder = name.lower()
    os.makedirs(folder, exist_ok=True)
    for f in ('index.html', 'manifest.webmanifest', 'sw.js'):
        text = open('3f/' + f, encoding='utf-8').read()
        text = text.replace('3F Chemistry', title).replace("CLASS='3F'", f"CLASS='{name}'").replace("REP='Chem rep'", f"REP='{rep}'").replace('homework-3f-', f'homework-{folder}-')
        if f == 'index.html': text = decorate(text, title)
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

text = open('3f/index.html', encoding='utf-8').read()
open('3f/index.html', 'w', encoding='utf-8').write(decorate(text, '3F Chemistry'))
