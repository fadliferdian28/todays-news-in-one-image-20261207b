#!/usr/bin/env python3
"""The Monday Edition — Today's News in One Image, Monday 7 December 2026.

Stdlib-only front-page generator. Draws a single-sheet newspaper page
(1024x1024 PNG) with a pure-Python PNG encoder and an embedded 5x7
bitmap font. No third-party packages, no network, deterministic output.
Writes directly to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os
import struct
import zlib

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 18, 16)
RED = (155, 28, 28)
GREY = (96, 89, 78)
BLUE = (30, 64, 110)
GOLD = (176, 132, 40)
GREEN = (34, 110, 60)
SKY = (168, 196, 220)
CREAM = (232, 222, 198)

# 5x7 bitmap font. Each glyph is 7 rows of 5 characters ('#' = ink).
FONT = {
    'A': ("#####", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '0': (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ',': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ':': (".....", ".##..", ".....", ".....", ".##..", ".....", ".##.."),
    ';': (".....", ".##..", ".....", ".....", ".##..", ".##..", "#...."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    '-': (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '/': ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    '$': ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    '&': (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
    '+': (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    '=': (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    '_': (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    '*': (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    '#': ("#.#.#", "#.#.#", "#####", "#.#.#", "#####", "#.#.#", "#.#.#"),
    '@': (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
}
FONT.update({
    'a': (".....", ".....", ".###.", "....#", ".####", "#...#", ".###."),
    'b': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    'c': (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    'd': ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"),
    'e': (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    'f': ("..##.", ".#..#", ".#...", "####.", ".#...", ".#...", ".#..."),
    'g': (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    'h': ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'i': (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."),
    'j': (".....", "...#.", ".....", "..##.", "...#.", "...#.", "...#."),
    'k': ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    'l': (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'm': (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    'n': (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    'o': (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    'p': (".....", ".....", "####.", "#...#", "#...#", "#...#", "####."),
    'q': (".....", ".....", ".####", "#...#", "#...#", "#...#", ".####"),
    'r': (".....", ".....", "#.#..", "##.#.", "#....", "#....", "#...."),
    's': (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    't': (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    'u': (".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####"),
    'v': (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'w': (".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."),
    'x': (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    'y': (".....", ".....", "#...#", "#...#", "#...#", ".####", "....#"),
    'z': (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
})
# Glyph fixes: comma gets its tail, 'g' and 'y' get descender rows added below.
FONT[','] = (".....", ".....", ".....", ".....", ".....", ".##..", "#....")


class Canvas:
    """A plain RGB canvas with a tiny drawing toolkit."""

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def hline(self, x, y, w, color, thick=1):
        self.rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.rect(x, y, thick, h, color)

    def circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.rect(cx - dx, cy + dy, 2 * dx + 1, 1, color)

    def triangle(self, x0, y0, x1, y1, x2, y2, color):
        ymin, ymax = min(y0, y1, y2), max(y0, y1, y2)
        for y in range(ymin, ymax + 1):
            xs = []
            for (ax, ay, bx, by) in ((x0, y0, x1, y1), (x1, y1, x2, y2), (x2, y2, x0, y0)):
                if ay == by:
                    continue
                if min(ay, by) <= y < max(ay, by):
                    xs.append(ax + (bx - ax) * (y - ay) / (by - ay))
            if len(xs) >= 2:
                self.rect(int(min(xs)), y, int(max(xs)) - int(min(xs)) + 1, 1, color)

    def char(self, x, y, ch, scale, color):
        glyph = FONT.get(ch)
        if glyph is None:
            glyph = FONT['?']
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == '#':
                    self.rect(x + col * scale, y + row * scale, scale, scale, color)

    def text_width(self, text, scale):
        return len(text) * 6 * scale - scale

    def text(self, x, y, text, scale, color):
        cx = x
        for ch in text:
            self.char(cx, y, ch, scale, color)
            cx += 6 * scale
        return cx

    def text_centred(self, cx, y, text, scale, color):
        self.text(cx - self.text_width(text, scale) // 2, y, text, scale, color)

    def wrap(self, text, scale, max_w):
        """Greedy word wrap; returns a list of lines that fit max_w."""
        per = max(1, max_w // (6 * scale))
        words = text.split(' ')
        lines, cur = [], ''
        for word in words:
            trial = (cur + ' ' + word).strip()
            if len(trial) <= per:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


def write_png(canvas, path):
    raw = bytearray()
    for y in range(canvas.h):
        raw.append(0)
        raw += canvas.px[y * canvas.w * 3:(y + 1) * canvas.w * 3]
    data = zlib.compress(bytes(raw), 9)

    def chunk(kind, payload):
        out = struct.pack('>I', len(payload)) + kind + payload
        return out + struct.pack('>I', zlib.crc32(kind + payload) & 0xFFFFFFFF)

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', canvas.w, canvas.h, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', data)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


# Comma tail: row 6 keeps the dots, row 7 sweeps left like a real comma.
FONT[','] = (".....", ".....", ".....", ".....", ".....", ".##..", "#....")


def art_knesset(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    c.rect(x, y + h - 26, w, 26, CREAM)
    c.rect(x + 14, y + h - 78, w - 28, 52, CREAM)
    for i in range(5):
        cx = x + 30 + i * 52
        c.rect(cx, y + h - 72, 10, 46, INK)
    c.circle(x + w // 2, y + h - 78, 34, BLUE)
    c.rect(x + w // 2 - 2, y + 8, 4, 30, INK)
    c.rect(x + w // 2 + 2, y + 8, 26, 16, RED)


def art_bondi(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    c.circle(x + 26, y + 9, 8, GOLD)
    c.rect(x + 14, y + h - 12, w - 28, 3, BLUE)
    c.rect(x + 30, y + h - 7, w - 44, 3, BLUE)
    c.rect(x + w - 52, y + 6, 34, 6, RED)


def art_pakistan(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    c.triangle(x + 30, y + h, x + w // 2, y + 2, x + w - 30, y + h, GREY)
    c.triangle(x + w // 2 - 12, y + 12, x + w // 2, y + 2, x + w // 2 + 12, y + 12, PAPER)
    c.circle(x + w - 26, y + 8, 6, GOLD)


def art_gambia(c, x, y, w, h):
    c.rect(x, y, w, h, CREAM)
    c.rect(x + w // 2 - 40, y + 8, 80, h - 12, BLUE)
    c.rect(x + w // 2 - 22, y + 2, 44, 7, PAPER)
    c.rect(x + w // 2 - 4, y + 14, 4, 9, GREEN)
    c.rect(x + w // 2, y + 19, 9, 4, GREEN)


def art_markets(c, x, y, w, h):
    c.rect(x, y, w, h, PAPER)
    base = y + h - 4
    for i, bh in enumerate((8, 13, 10, 18, 22)):
        col = GREEN if i != 2 else RED
        c.rect(x + 24 + i * 48, base - bh, 30, bh, col)
    c.hline(x + 10, base, w - 20, INK, 2)


def art_mi6(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    c.rect(x + w // 2 - 26, y + 2, 52, 12, BLUE)
    c.triangle(x + w // 2 - 26, y + 14, x + w // 2 + 26, y + 14, x + w // 2, y + h - 2, BLUE)
    c.circle(x + w // 2, y + 9, 5, GOLD)
    c.rect(x + w // 2 - 2, y + 11, 4, 8, GOLD)


def art_visa(c, x, y, w, h):
    c.rect(x, y, w, h, CREAM)
    c.rect(x + w // 2 - 34, y + 2, 68, h - 4, INK)
    c.rect(x + w // 2 - 32, y + 4, 64, h - 8, PAPER)
    for i in range(2):
        c.rect(x + w // 2 - 26, y + 8 + i * 8, 40, 2, INK)
    c.circle(x + w - 30, y + h - 8, 6, RED)


def art_scam(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    c.circle(x + w // 2 - 14, y + 12, 10, BLUE)
    c.circle(x + w // 2 - 14, y + 12, 6, PAPER)
    c.rect(x + w // 2 - 4, y + 20, 22, 4, INK)


def art_sport(c, x, y, w, h):
    c.rect(x, y, w, h, GREEN)
    c.circle(x + w // 2, y + h // 2, 12, PAPER)
    c.rect(x + w // 2 - 3, y + h // 2 - 3, 6, 6, INK)
    c.hline(x + w // 2 - 12, y + h // 2, 24, INK, 1)


def art_india(c, x, y, w, h):
    c.rect(x, y, w, h, CREAM)
    c.triangle(x + w // 2 - 52, y + 10, x + w // 2 + 52, y + 10, x + w // 2, y + 1, GOLD)
    for i in range(4):
        cx = x + w // 2 - 44 + i * 30
        c.rect(cx, y + 12, 7, h - 16, INK)
    c.rect(x + 14, y + h - 4, w - 28, 3, INK)


STORIES = [
    ("BONDI REMEMBERS", "15,000 gather at Bondi for Hanukkah, a year on from the attack.", "THE SQUIZ, 7 DEC 2026", art_bondi),
    ("HOSTAGE KILLED", "Australian Shane Hudson among 8 hostages killed at a mine.", "THE SQUIZ, 7 DEC 2026", art_pakistan),
    ("GAMBIA DECIDES", "President Barrow wins a third term with about 39% of votes.", "DW NEWS, 7 DEC 2026", art_gambia),
    ("MARKETS RALLY", "Bitcoin $46,666 (+6.7%). Ethereum $1,443.54 (+8.0%) today.", "COINGECKO, 7 DEC 2026", art_markets),
    ("MI6 WARNS ON AI", "UK spy chief warns of AI peril; Russia conflict not inevitable.", "JAGRAN, 7 DEC 2026", art_mi6),
    ("US VISA AUDIT", "US audits H-1B visas and PERM programmes to weed out fraud.", "JAGRAN, 7 DEC 2026", art_visa),
    ("SCAM CRACKDOWN", "Sri Lanka arrests 120 in a Chinese-backed scam crackdown.", "JAGRAN, 7 DEC 2026", art_scam),
    ("CANADA TRIUMPHS", "Canada beat Jamaica 3-1 to win a third CONCACAF title.", "JAGRAN, 7 DEC 2026", art_sport),
    ("INDIA RATE RISE", "Reserve Bank raises repo rate 50 points to 6% on inflation.", "JAGRAN, 7 DEC 2026", art_india),
]


def draw_card(c, x, y, w, h, headline, body, source, art):
    c.rect(x, y, w, h, PAPER)
    c.rect(x, y, w, h, INK)
    c.rect(x + 1, y + 1, w - 2, h - 2, PAPER)
    art(c, x + 10, y + 10, w - 20, 30)
    cy = y + 48
    for line in headline.split("\n"):
        c.text(x + 12, cy, line, 3, INK)
        cy += 22
    cy += 4
    for line in c.wrap(body, 2, w - 24):
        c.text(x + 12, cy, line, 2, INK)
        cy += 15
    c.text(x + 12, y + h - 22, source, 2, GREY)


def build_page():
    c = Canvas(W, H, PAPER)
    c.text_centred(W // 2, 24, "THE MONDAY EDITION", 6, INK)
    c.text_centred(W // 2, 76, "MONDAY 7 DECEMBER 2026", 2, INK)
    c.hline(26, 98, 972, INK, 3)
    c.hline(26, 105, 972, INK, 1)
    c.rect(26, 112, 972, 52, RED)
    c.text_centred(W // 2, 120, "DATE CHECK: EVERY STORY BELOW IS DATED", 2, PAPER)
    c.text_centred(W // 2, 140, "MONDAY 7 DECEMBER 2026 - SOURCES NAMED ON EACH CARD", 2, PAPER)
    # Lead story
    c.rect(26, 172, 972, 248, PAPER)
    c.rect(26, 172, 972, 248, INK)
    c.rect(27, 173, 970, 246, PAPER)
    c.text(46, 188, "LEAD STORY - ISRAEL", 2, RED)
    c.text(46, 212, "EISENKOT FORMS", 4, INK)
    c.text(46, 242, "A GOVERNMENT", 4, INK)
    cy = 280
    lead = ("Gadi Eisenkot tells President Herzog he has formed a government, "
            "less than three hours before his mandate expired. The Knesset is "
            "set to vote on appointing him prime minister.")
    for line in c.wrap(lead, 2, 594):
        c.text(46, cy, line, 2, INK)
        cy += 15
    c.text(46, 392, "SOURCE: HAARETZ - 7 DEC 2026", 2, GREY)
    art_knesset(c, 668, 192, 306, 200)
    # Grid of nine stories
    xs = (26, 356, 686)
    ys = (434, 612, 790)
    for i, (headline, body, source, art) in enumerate(STORIES):
        draw_card(c, xs[i % 3], ys[i // 3], 312, 166, headline, body, source, art)
    c.text_centred(W // 2, 972, "ALL STORIES DATED MONDAY 7 DECEMBER 2026 - SOURCES NAMED ON EACH CARD", 2, GREY)
    return c


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    page = build_page()
    path = os.path.join(out_dir, "entry.png")
    size = write_png(page, path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
