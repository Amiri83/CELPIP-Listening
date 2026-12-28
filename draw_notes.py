"""Draws tests/<id>/notes.txt as a handwritten page, tests/<id>/notes.png. Only redraws a page when its text changed.
Needs Pillow. Font: fonts/pen.ttf (SIL Open Font License, see fonts/LICENSE)."""
import glob, hashlib, math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

STYLE = '1'  # change this to redraw every page
W, PAD, LINE = 1080, 34, 62
INK, RED, PAPER, RULE = (24, 42, 110), (196, 38, 34), (253, 252, 246), (205, 219, 234)
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'pen.ttf')
SIZE = 60


class Pen:
    def __init__(self, im, seed, size=SIZE):
        self.im, self.d, self.r = im, ImageDraw.Draw(im), random.Random(seed)
        self.f = ImageFont.truetype(FONT, size)
        self.small = ImageFont.truetype(FONT, 42)

    def stroke(self, pts, ink=INK, w=4):
        """a slightly shaky line through the points"""
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 14))
            out += [(x0 + (x1 - x0) * i / n + self.r.uniform(-.9, .9), y0 + (y1 - y0) * i / n + self.r.uniform(-.9, .9)) for i in range(n)]
        out.append(pts[-1])
        self.d.line(out, fill=ink, width=w, joint='curve')
        for x, y in (out[0], out[-1]): self.d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=ink)

    def width(self, word, f=None):
        f = f or self.f
        return sum({'→': 54, '✗': 40, '★': 46, '↑': 26}.get(c) or f.getlength(c) for c in word)

    def word(self, x, y, word, f=None, ink=INK):
        """y is the line the word sits on"""
        f = f or self.f; dy = self.r.uniform(-2, 2); y += 12
        for c in word:
            j = lambda a=2.5: self.r.uniform(-a, a)
            if c == '→':
                self.stroke([(x + 5, y - 15 + j()), (x + 46, y - 16 + j())], ink); self.stroke([(x + 34, y - 27 + j()), (x + 47, y - 16), (x + 33, y - 5 + j())], ink); x += 54; continue
            if c == '↑':
                self.stroke([(x + 12, y), (x + 13, y - 34)], ink); self.stroke([(x + 3, y - 23), (x + 13, y - 35), (x + 23, y - 23)], ink); x += 26; continue
            if c == '✗':
                self.stroke([(x + 6, y - 31 + j()), (x + 33, y - 1 + j())], ink, 5); self.stroke([(x + 33, y - 32 + j()), (x + 5, y + j())], ink, 5); x += 40; continue
            if c == '★':
                p = [(x + 22 + 19 * math.sin(a * .8 * math.pi) + j(1.5), y - 17 - 19 * math.cos(a * .8 * math.pi) + j(1.5)) for a in range(5)]
                self.stroke(p + [p[0]], ink, 4); x += 46; continue
            adv = f.getlength(c)
            if c != ' ':
                g = Image.new('L', (int(adv) + 44, 120), 0)
                ImageDraw.Draw(g).text((22, 80), c, font=f, fill=255, anchor='ls', stroke_width=1 if f is self.f else 0)
                g = g.rotate(self.r.uniform(-2.5, 2.5), Image.BICUBIC, center=(22 + adv / 2, 70))
                self.im.paste(ink, (int(x - 22), int(y - 80 + dy + self.r.uniform(-1.2, 1.2))), g)
            x += adv
        return x

    def note(self, x, y, room, text, q):
        """writes one note, returns the next free line"""
        text = text.replace('–', '-').replace('½', '1/2'); lines, cur = [], ''
        words = text.split(' ')
        extra = 62 if q else 0
        for w in words:
            t = (cur + ' ' + w).strip()
            if cur and self.width(t) > room: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        if self.width(cur) + extra > room + 34: lines.append('')
        for i, l in enumerate(lines):
            e = self.word(x + (18 if i else 0) + self.r.uniform(-3, 5), y, l) if l else x + 18
            if i == len(lines) - 1 and q:
                cx, cy = e + 32, y - 5
                k = self.r.uniform(1.04, 1.12)
                self.d.line([(cx + 21 * k ** (a / 60) * math.cos(a / 30 * math.pi - 1), cy + 22 * math.sin(a / 30 * math.pi - 1)) for a in range(64)], fill=RED, width=3, joint='curve')
                self.word(cx - self.small.getlength(str(q)) / 2, cy + 1, str(q), self.small, RED)
            y += LINE
        return y


def measure(parts, two, names):
    """draws on a scratch page to learn the height"""
    im = Image.new('RGB', (W, 6000), PAPER)
    return write(im, parts, two, names)


def write(im, parts, two, names):
    if any(r[0] in '123' for s in parts for r in s): return write3(im, parts, names)
    p = Pen(im, 7); mid = W // 2; y0 = 2 * LINE - 8; tops = []
    room = (mid - PAD - 26) if two else W - 2 * PAD - 20
    if two:
        for c, x in (('M', PAD + 190), ('W', mid + 215)):
            p.word(x, y0, c); p.stroke([(x - 8, y0 + 19), (x + 42, y0 + 17)])
        y0 += LINE
    for k, rows in enumerate(parts):
        if k:
            p.stroke([(PAD - 10, y0 - 30), (W - PAD + 10, y0 - 33)], INK, 4); y0 += LINE - 8 + 8
        cur = {'M': y0, 'W': y0, 'N': y0}; last = y0
        for who, text, q in rows:
            y = max(cur[who], last); last = y
            cur[who] = p.note(mid + 22 if who == 'W' else PAD, y, room, text, q)
        y0 = max(cur.values())
    if two: p.stroke([(mid + 2, LINE + 4), (mid - 2, y0 - LINE + 22)], INK, 4)
    return y0


def write3(im, parts, names):
    """three speakers, three columns with the names on top"""
    p = Pen(im, 7, 50); y0 = 2 * LINE - 8; w = (W - 2 * 14) / 3; xs = [14 + w * i + (0 if i == 0 else 16) for i in range(3)]
    for x, n in zip(xs, names):
        e = p.word(x + 50, y0, n); p.stroke([(x + 44, y0 + 19), (e + 6, y0 + 17)])
    y0 += LINE; cur = [y0] * 3; last = y0
    for who, text, q in parts[0]:
        i = int(who) - 1; y = max(cur[i], last); last = y; cur[i] = p.note(xs[i], y, w - 34, text, q)
    y0 = max(cur)
    for i in (1, 2): p.stroke([(14 + w * i + 2, LINE + 4), (14 + w * i - 2, y0 - LINE + 22)], INK, 4)
    return y0


def draw(sid, parts, text, names=()):
    path = f'tests/{sid}/notes.png'; text += ' '.join(names) if parts[0][0][0] in '123' else ''; sig = hashlib.sha256((STYLE + text).encode()).hexdigest()[:16]
    if os.path.exists(path) and Image.open(path).info.get('notes') == sig: return False
    two = any(r[0] != 'N' for s in parts for r in s)
    h = (measure(parts, two, names) // LINE + 1) * LINE
    im = Image.new('RGB', (W, h), PAPER); d = ImageDraw.Draw(im)
    for y in range(2 * LINE, h, LINE): d.line([(0, y), (W, y)], fill=RULE, width=2)
    write(im, parts, two, names)
    meta = PngImagePlugin.PngInfo(); meta.add_text('notes', sig)
    im.quantize(24, dither=Image.Dither.NONE).save(path, pnginfo=meta)
    return True
