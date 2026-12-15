"""Deterministic GitHub profile artwork from the owner's unchanged photograph.

No network, account statistics, credentials, external fonts or generated headshots.
Character-cell geometry compensates for the width/height of a monospace glyph.
"""
from html import escape
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
PHOTO = ROOT / "profile.jpg"
ASCII_CHARS = "@%#*+=-:. "
ASCII_WIDTH = 84
CELL_WIDTH = 5.4
CELL_HEIGHT = 10.2
ASCII_HEIGHT = round(ASCII_WIDTH * CELL_WIDTH / CELL_HEIGHT)
PHOTO_SHA256 = "2eb0bc361e8441c153f30c753e14a9d5b3bf0c2ea5fb0d190367c7e9508f0a70"


def image_to_ascii(dark=False):
    """Keep the source crop square; compress samples, not the displayed face."""
    with Image.open(PHOTO) as source:
        image = ImageOps.exif_transpose(source).convert("L")
        width, height = image.size
        # Head and shoulders from the existing portrait; the original is never saved/modified.
        side = min(width, height) * 0.74
        left = (width - side) / 2
        top = height * 0.015
        image = image.crop((left, top, left + side, top + side))
        image = ImageOps.autocontrast(image, cutoff=1)
        image = image.resize((ASCII_WIDTH, ASCII_HEIGHT), Image.Resampling.LANCZOS)
        pixels = list(image.get_flattened_data())
    rows = []
    for y in range(ASCII_HEIGHT):
        line = []
        for x in range(ASCII_WIDTH):
            value = pixels[y * ASCII_WIDTH + x]
            # Bright ink on dark, dark ink on light: preserve the photograph's tonal polarity.
            level = (255 - value) if dark else value
            line.append(ASCII_CHARS[round(level / 255 * (len(ASCII_CHARS) - 1))])
        rows.append("".join(line))
    return rows


def make_svg(dark=False, mobile=False):
    """GitHub-safe, self-contained artwork using the preserved character portrait."""
    import base64
    width, height = (600, 980) if mobile else (1200, 720)
    p = dict(bg='#0B1220', panel='#101F30', ink='#F8FAFC', muted='#ADC4D7', cyan='#E5C46E', gold='#D4AF37', blue='#2563EB', border='#2A4055') if dark else dict(bg='#F8FAFC', panel='#FFFFFF', ink='#0B1220', muted='#43566A', cyan='#78570D', gold='#805D0B', blue='#2563EB', border='#C6D5E2')
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
           '<title id="title">Isaac Oluwole Adigun · Hephzibah Behulah</title>',
           '<desc id="description">The existing profile portrait rendered in characters inside a circuit-inspired frame. Electrical installation at Centerline Design, software, data and security learning. Five Hephzibah Behulah brands.</desc>',
           '<defs><linearGradient id="edge" x2="1" y2="1"><stop stop-color="#E5C46E"/><stop offset=".55" stop-color="#2563EB"/><stop offset="1" stop-color="#D4AF37"/></linearGradient>',
           '<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="'+p['border']+'" stroke-width=".5"/></pattern>',
           '<filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="6"/></filter></defs>',
           f'<rect width="{width}" height="{height}" rx="24" fill="{p["bg"]}"/>',
           f'<rect x="12" y="12" width="{width-24}" height="{height-24}" rx="18" fill="url(#grid)" opacity=".38"/>']
    def text(x, y, value, size=20, color='ink', weight=400, mono=False, spacing=None):
        family = 'ui-monospace,Consolas,monospace' if mono else 'Segoe UI,Arial,sans-serif'
        extra = f' letter-spacing="{spacing}"' if spacing is not None else ''
        svg.append(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{p[color]}"{extra}>{escape(value)}</text>')
    # The approved corporate file is embedded byte-for-byte, never replaced.
    logo = base64.b64encode((ROOT/'assets/hb-official.jpg').read_bytes()).decode('ascii')
    svg.append(f'<image x="28" y="24" width="90" height="54" preserveAspectRatio="xMidYMid meet" href="data:image/jpeg;base64,{logo}"/>')
    text(138, 46, 'HEPHZIBAH BEHULAH', 15, 'gold', 750, spacing=2)
    text(138, 74, 'ISAAC OLUWOLE ADIGUN', 21 if mobile else 25, weight=750)
    svg.append(f'<path d="M28 100H{width-28}" stroke="{p["border"]}"/>')
    frame_x, frame_y = (42, 136) if mobile else (28, 132)
    frame_w, frame_h = 516, 486
    outline = f'M{frame_x+20} {frame_y}H{frame_x+frame_w-36}L{frame_x+frame_w} {frame_y+36}V{frame_y+frame_h-20}L{frame_x+frame_w-20} {frame_y+frame_h}H{frame_x+36}L{frame_x} {frame_y+frame_h-36}V{frame_y+20}Z'
    svg.append(f'<path d="{outline}" fill="{p["bg"]}" stroke="url(#edge)" stroke-width="2"/>')
    if dark:
        svg.append(f'<path d="{outline}" fill="none" stroke="url(#edge)" stroke-width="2" filter="url(#glow)" opacity=".65"/>')
    px, py = frame_x+31.2, frame_y+25
    for index, row in enumerate(image_to_ascii(dark)):
        svg.append(f'<text x="{px}" y="{py+index*CELL_HEIGHT:.1f}" font-family="ui-monospace,Consolas,monospace" font-size="9" font-weight="600" fill="{p["cyan"] if dark else p["ink"]}" textLength="{ASCII_WIDTH*CELL_WIDTH:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(row)}</text>')
    for dx,dy in [(10,56),(frame_w-10,frame_h-56)]:
        svg.append(f'<circle cx="{frame_x+dx}" cy="{frame_y+dy}" r="3" fill="{p["gold"]}"/>')
    if mobile:
        x=42
        text(x, 660, 'FROM CIRCUITS', 38, weight=800)
        text(x, 708, 'TO INTELLIGENCE.', 38, 'cyan', 800)
        text(x, 747, 'Installation & Electrics · Centerline Design', 18, 'muted')
        text(x, 779, 'Python · Data · Machine Learning · Security', 17, 'muted')
        text(x, 822, 'ENGINEERING ROOTS. DIGITAL HORIZONS.', 15, 'gold', 650, True)
    else:
        x=590
        text(x, 157, 'ENGINEERING / SOFTWARE / DATA / SECURITY', 12, 'cyan', 600, True, 1)
        text(x, 226, 'FROM CIRCUITS', 48, weight=800)
        text(x, 286, 'TO INTELLIGENCE.', 48, 'cyan', 800)
        text(x, 334, 'Installation & Electrics · Centerline Design', 20, 'muted')
        text(x, 369, 'An electrical foundation. A digital direction.', 20, 'muted')
        svg.append(f'<path d="M{x} 400H1150" stroke="{p["border"]}"/>')
        text(x, 437, 'LEARNING THAT BECOMES PRACTICE', 13, 'gold', 700, True, .8)
        for bx, by, title, year in [(590,458,'Python Foundations','2024'),(878,458,'Data Analytics','2025'),(590,518,'Machine Learning / AI','2025'),(878,518,'Cybersecurity Beginners','2026')]:
            svg.append(f'<rect x="{bx}" y="{by}" width="270" height="46" rx="8" fill="{p["panel"]}" stroke="{p["border"]}"/>')
            text(bx+12, by+20, title, 15, weight=650)
            text(bx+12, by+36, 'ReDI School · '+year, 11, 'muted', mono=True)
        text(x, 607, 'OBSERVE → BUILD → TEST → REFINE', 17, 'ink', 650, True)
    # Five official brands, with deliberately drawn functional pictograms.
    brands=[('Elektroniker','#22D3EE'),('Trading','#22C55E'),('AI','#A78BFA'),('Evangelist','#D4AF37'),('Politics','#F97316')]
    y=866 if mobile else 650
    for i,(name,accent) in enumerate(brands):
        col=i%3 if mobile else i
        row=i//3 if mobile else 0
        bx=(30+col*184) if mobile else (28+i*232)
        by=y+row*48
        bw=172 if mobile else 216
        svg.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="36" rx="7" fill="{p["panel"]}" stroke="{accent}" stroke-opacity=".7"/>')
        ix,iy=bx+12,by+9
        shapes=[f'<path d="M{ix+10} {iy}l-9 10h7l-4 9 13-13h-8z"/>',f'<path d="M{ix} {iy}v18h20m-17-5 5-6 5 3 6-10" fill="none"/>',f'<rect x="{ix}" y="{iy+4}" width="19" height="14" rx="3" fill="none"/><path d="M{ix+9} {iy}v4m-5 6h2m5 0h2" fill="none"/>',f'<path d="M{ix+9} {iy}v19m-6-13h12" fill="none"/>',f'<path d="M{ix} {iy+5}l10-5 10 5zM{ix} {iy+19}h20M{ix+4} {iy+8}v9M{ix+10} {iy+8}v9M{ix+16} {iy+8}v9" fill="none"/>']
        svg.append(f'<g fill="{accent}" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{shapes[i]}</g>')
        text(bx+42,by+24,name,16,'ink',650)
    svg.append('</svg>')
    return '\n'.join(svg)+'\n'


def main():
    for mobile in (False, True):
        for dark in (False, True):
            name = ("dark" if dark else "light") + ("_mobile.svg" if mobile else "_mode.svg")
            (ROOT / name).write_text(make_svg(dark, mobile), encoding="utf-8")
    print("Generated four deterministic profile SVGs from the unchanged portrait.")


if __name__ == "__main__":
    main()
