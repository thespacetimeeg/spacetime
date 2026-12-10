from PIL import Image

shots = [
    ('/downloads/cloud-browser-20261209-134329.png', 'stages-desktop'),
    ('/downloads/cloud-browser-20261209-134335.png', 'maps-desktop'),
    ('/downloads/cloud-browser-20261209-134355.png', 'games-desktop'),
    ('/downloads/cloud-browser-20261209-134417.png', 'chat-desktop'),
    ('/downloads/cloud-browser-20261209-134453.png', 'stages-mobile'),
    ('/downloads/cloud-browser-20261209-134530.png', 'maps-mobile'),
    ('/downloads/cloud-browser-20261209-134518.png', 'chat-mobile'),
]

pages = []
for path, name in shots:
    im = Image.open(path).convert('RGB')
    w, h = im.size
    im = im.crop((0, int(h * 0.03), w, h))
    if im.width < 500:  # mobile shot: put two per landscape page later
        pages.append(im)
    else:
        canvas = Image.new('RGB', (1754, 1240), 'white')
        scale = min(1754 / im.width, 1240 / im.height)
        nw, nh = int(im.width * scale), int(im.height * scale)
        canvas.paste(im.resize((nw, nh), Image.LANCZOS), ((1754 - nw) // 2, (1240 - nh) // 2))
        pages.append(canvas)

# pair the mobile shots side by side on one landscape page
mobile = [p for p in pages if p.width < 500]
others = [p for p in pages if p.width >= 500]
if mobile:
    ph = 1240
    heights = [int(m.height * (ph - 40) / m.height) for m in mobile]
    widths = [int(m.width * (ph - 40) / m.height) for m in mobile]
    total_w = sum(widths) + 40 * (len(mobile) + 1)
    sheet = Image.new('RGB', (max(1754, total_w), ph), 'white')
    x = 40
    for m, w, h in zip(mobile, widths, heights):
        sheet.paste(m.resize((w, h), Image.LANCZOS), (x, 20))
        x += w + 40
    others.append(sheet)

dst = '/downloads/spacetime-typography.pdf'
others[0].save(dst, 'PDF', resolution=150.0, save_all=True, append_images=others[1:])
print(dst, len(others), 'pages')
