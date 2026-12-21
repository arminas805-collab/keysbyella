"""Cute Christmas falling-note reel renderer (1080x1920 @30fps). Audio from piano.py."""
import math, os, subprocess, sys, shutil, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

W, H, FPS = 1080, 1920, 30
POPPINS_B = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
POPPINS_M = '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'

NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
CANDY = [(255, 112, 158), (255, 146, 120), (255, 184, 92), (255, 216, 96), (248, 238, 108), (168, 236, 128),
         (104, 224, 168), (96, 214, 226), (108, 178, 255), (140, 150, 255), (190, 138, 255), (232, 128, 240)]
BLACK = {1, 3, 6, 8, 10}

SPEED = 400.0          # px per second the notes fall
KEY_TOP = 1300
KEY_H = 400
FALL_TOP = 590          # notes fade in below the title area


def isblack(m):
    return (m % 12) in BLACK


def font(p, s):
    return ImageFont.truetype(p, s)


def text_sprite(txt, f, fill, stroke=0, stroke_fill=(0, 0, 0), pad=10):
    tmp = Image.new('RGBA', (10, 10))
    d = ImageDraw.Draw(tmp)
    bb = d.multiline_textbbox((0, 0), txt, font=f, stroke_width=stroke, spacing=8, align='center')
    w, h = int(math.ceil(bb[2] - bb[0])) + 2 * pad, int(math.ceil(bb[3] - bb[1])) + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).multiline_text((pad - bb[0], pad - bb[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill, spacing=8, align='center')
    return np.array(im)


def emoji_sprite(ch, size):
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMOJI, 109), embedded_color=True)
    bb = im.getbbox() or (0, 0, 136, 128)
    im = im.crop(bb)
    s = size / max(im.size)
    return np.array(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS))


def blit(f, s, x, y, alpha=1.0):
    h, w = s.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    sub = s[y0 - y:y1 - y, x0 - x:x1 - x]
    a = sub[..., 3:4].astype(np.float32) * (alpha / 255.0)
    d = f[y0:y1, x0:x1]
    d[:] = (d * (1 - a) + sub[..., :3] * a).astype(np.uint8)


def rrect(img, x0, y0, x1, y1, r, col, aa=cv2.LINE_AA):
    r = int(max(1, min(r, (x1 - x0) // 2, (y1 - y0) // 2)))
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    cv2.rectangle(img, (x0 + r, y0), (x1 - r, y1), col, -1)
    cv2.rectangle(img, (x0, y0 + r), (x1, y1 - r), col, -1)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        cv2.circle(img, (cx, cy), r, col, -1, aa)


# --------------------------------------------------------------------------- sprites
def ss_draw(w, h, fn, k=4):
    im = Image.new('RGBA', (w * k, h * k), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), k)
    return np.array(im.resize((w, h), Image.LANCZOS))


def snowman_sprite():
    def d(g, k):
        # body
        g.ellipse([30 * k, 130 * k, 170 * k, 270 * k], fill=(250, 250, 255, 255), outline=(200, 215, 240, 255), width=2 * k)
        g.ellipse([55 * k, 50 * k, 145 * k, 140 * k], fill=(252, 252, 255, 255), outline=(200, 215, 240, 255), width=2 * k)
        # scarf
        g.rounded_rectangle([48 * k, 122 * k, 152 * k, 146 * k], 10 * k, fill=(226, 60, 80, 255))
        g.rounded_rectangle([118 * k, 138 * k, 142 * k, 190 * k], 8 * k, fill=(226, 60, 80, 255))
        g.rectangle([118 * k, 160 * k, 142 * k, 166 * k], fill=(255, 255, 255, 255))
        # hat
        g.polygon([(60 * k, 66 * k), (100 * k, 6 * k), (142 * k, 66 * k)], fill=(226, 60, 80, 255))
        g.rounded_rectangle([54 * k, 56 * k, 148 * k, 76 * k], 10 * k, fill=(255, 255, 255, 255))
        g.ellipse([88 * k, 0, 112 * k, 24 * k], fill=(255, 255, 255, 255))
        # face
        g.ellipse([78 * k, 94 * k, 88 * k, 106 * k], fill=(40, 30, 60, 255))
        g.ellipse([112 * k, 94 * k, 122 * k, 106 * k], fill=(40, 30, 60, 255))
        g.ellipse([81 * k, 96 * k, 84 * k, 99 * k], fill=(255, 255, 255, 255))
        g.ellipse([115 * k, 96 * k, 118 * k, 99 * k], fill=(255, 255, 255, 255))
        g.ellipse([64 * k, 104 * k, 82 * k, 118 * k], fill=(255, 150, 170, 190))
        g.ellipse([118 * k, 104 * k, 136 * k, 118 * k], fill=(255, 150, 170, 190))
        g.polygon([(98 * k, 106 * k), (122 * k, 114 * k), (98 * k, 120 * k)], fill=(255, 150, 60, 255))
        g.arc([88 * k, 108 * k, 112 * k, 124 * k], 20, 160, fill=(40, 30, 60, 255), width=2 * k)
        # buttons + arms
        for y in (170, 200, 230):
            g.ellipse([96 * k, y * k, 108 * k, (y + 12) * k], fill=(60, 50, 90, 255))
        g.line([(34 * k, 175 * k), (4 * k, 150 * k)], fill=(110, 70, 50, 255), width=5 * k)
        g.line([(166 * k, 175 * k), (196 * k, 150 * k)], fill=(110, 70, 50, 255), width=5 * k)
    return ss_draw(200, 272, d)


def gift_sprite(col=(226, 60, 80)):
    def d(g, k):
        g.rounded_rectangle([14 * k, 70 * k, 146 * k, 150 * k], 12 * k, fill=col + (255,))
        g.rounded_rectangle([8 * k, 50 * k, 152 * k, 84 * k], 12 * k, fill=tuple(min(255, int(c * 1.12)) for c in col) + (255,))
        g.rectangle([68 * k, 50 * k, 92 * k, 150 * k], fill=(255, 226, 120, 255))
        g.ellipse([36 * k, 12 * k, 82 * k, 54 * k], outline=(255, 226, 120, 255), width=9 * k)
        g.ellipse([78 * k, 12 * k, 124 * k, 54 * k], outline=(255, 226, 120, 255), width=9 * k)
        g.ellipse([70 * k, 36 * k, 90 * k, 56 * k], fill=(255, 226, 120, 255))
        g.ellipse([46 * k, 104 * k, 58 * k, 116 * k], fill=(40, 30, 60, 255))
        g.ellipse([102 * k, 104 * k, 114 * k, 116 * k], fill=(40, 30, 60, 255))
        g.ellipse([36 * k, 114 * k, 54 * k, 128 * k], fill=(255, 190, 200, 200))
        g.ellipse([106 * k, 114 * k, 124 * k, 128 * k], fill=(255, 190, 200, 200))
        g.arc([68 * k, 108 * k, 92 * k, 126 * k], 20, 160, fill=(40, 30, 60, 255), width=2 * k)
    return ss_draw(160, 160, d)


def star_sprite(size, col):
    def d(g, k):
        c = size * k / 2
        pts = []
        for i in range(10):
            r = c * (1 if i % 2 == 0 else 0.42)
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((c + r * math.cos(a), c + r * math.sin(a)))
        g.polygon(pts, fill=col + (255,))
    return ss_draw(size, size, d)


def bulb_sprite(col):
    def d(g, k):
        g.rounded_rectangle([9 * k, 0, 23 * k, 10 * k], 3 * k, fill=(90, 80, 70, 255))
        g.ellipse([4 * k, 6 * k, 28 * k, 38 * k], fill=col + (255,))
        g.ellipse([9 * k, 12 * k, 15 * k, 20 * k], fill=(255, 255, 255, 190))
    return ss_draw(32, 40, d)


def glow_sprite(r, col):
    s = np.zeros((2 * r, 2 * r, 4), np.uint8)
    yy, xx = np.mgrid[-r:r, -r:r]
    a = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 2
    s[..., :3] = col
    s[..., 3] = (a * 255).astype(np.uint8)
    return s


# --------------------------------------------------------------------------- scene
class Scene:
    def __init__(self, song):
        self.song = song
        self.plain = song.get('theme') == 'plain'   # no Christmas decor (posts after 25 Dec)
        notes = song['notes']
        lo = min(n['m'] for n in notes); hi = max(n['m'] for n in notes)
        # keyboard range: start on C, end on B/E, at least 15 white keys
        start = lo - (lo % 12)
        end = hi + (11 - hi % 12)
        wk = lambda a, b: sum(1 for m in range(a, b + 1) if not isblack(m))
        while wk(start, end) < 15:
            if (lo - start) <= (end - hi):
                start -= 12
            else:
                end += 12
        # trim whole octaves not needed
        while wk(start, end) > 15 and start + 12 <= lo and wk(start + 12, end) >= 15:
            start += 12
        while wk(start, end) > 15 and end - 12 >= hi and wk(start, end - 12) >= 15:
            end -= 12
        self.start, self.end = start, end
        self.nw = wk(start, end)
        self.kw = W / self.nw
        self.kx = {}
        wi = 0
        for m in range(start, end + 1):
            if not isblack(m):
                self.kx[m] = (wi * self.kw, (wi + 1) * self.kw)
                wi += 1
        bw = self.kw * 0.62
        for m in range(start, end + 1):
            if isblack(m):
                c = self.kx[m - 1][1] if (m - 1) in self.kx else self.kx[m + 1][0]
                self.kx[m] = (c - bw / 2, c + bw / 2)
        self.fn = {k: font(POPPINS_B, k) for k in (28, 34, 40, 52, 64, 76, 92)}
        self.fm = {k: font(POPPINS_M, k) for k in (28, 34, 40)}
        self.build_static()
        rng = np.random.default_rng(3)
        self.flakes = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 7), rng.uniform(40, 130), rng.uniform(0, 6.28), rng.uniform(0.5, 1.6)) for _ in range(70)]
        self.stars = [(rng.uniform(0, W), rng.uniform(120, 1250), rng.uniform(1.5, 3.6), rng.uniform(0, 6.28), rng.uniform(0.6, 2.0)) for _ in range(46)]
        self.sn = snowman_sprite(); self.sn = cv2.resize(self.sn, (150, 204), interpolation=cv2.INTER_AREA)
        self.gift = cv2.resize(gift_sprite(), (120, 120), interpolation=cv2.INTER_AREA)
        self.hook = text_sprite(song['hook'], self.fn[76], (255, 226, 60, 255), stroke=7, stroke_fill=(60, 20, 70, 255))
        if self.hook.shape[1] > W - 60:
            self.hook = text_sprite(song['hook'], self.fn[64], (255, 226, 60, 255), stroke=6, stroke_fill=(60, 20, 70, 255))
        self.title = text_sprite(song['title'], self.fn[52], (255, 255, 255, 255))
        self.sub = text_sprite(song.get('sub', ''), self.fm[34], (232, 214, 255, 255)) if song.get('sub') else None
        self.brand = text_sprite('@keysbyella', self.fn[40], (255, 255, 255, 255))
        self.save = text_sprite('save for later', self.fn[34], (80, 30, 90, 255))
        self.bookmark = emoji_sprite('\U0001F516', 44)
        self.tree = emoji_sprite('\U0001F3B9' if self.plain else '\U0001F384', 48 if self.plain else 64)
        self.sparkle = emoji_sprite('✨', 56)
        self.bulb = [bulb_sprite(c) for c in [(255, 120, 150), (255, 210, 100), (140, 230, 170), (130, 200, 255), (200, 160, 255)]]
        self.glow = {c: glow_sprite(46, CANDY[c]) for c in range(12)}
        self.bglow = [glow_sprite(26, c) for c in [(255, 120, 150), (255, 210, 100), (140, 230, 170), (130, 200, 255), (200, 160, 255)]]
        self.chord_sprites = {}
        self.events = sorted(notes, key=lambda n: n['t'])
        self.labels = song.get('labels', [])
        self.caps = song.get('caps', [])
        self.dur = song['duration']

    # ---- static layers
    def build_static(self):
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        top = np.array([22, 14, 52], np.float32); mid = np.array([58, 26, 96], np.float32); bot = np.array([86, 36, 112], np.float32)
        g = np.where(y < 0.6, top + (mid - top) * (y / 0.6), mid + (bot - mid) * ((y - 0.6) / 0.4))
        bg = np.repeat(g, W, axis=1).astype(np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        vig = 1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 1.1)) ** 2)
        bg *= np.clip(vig, 0.55, 1)[..., None]
        bg = bg.astype(np.uint8)
        # distant pines with tiny lights behind the falling area (very soft)
        tree = np.zeros_like(bg)
        rng = np.random.default_rng(9)
        for x in ([] if self.plain else range(-20, W + 60, 130)):
            hgt = rng.integers(260, 420); base = KEY_TOP + 30
            for i in range(4):
                w = 120 - i * 24; top_y = base - hgt + i * (hgt // 4) - 0
                pts = np.array([[x, base - hgt + i * hgt // 4 - 30], [x - w // 2 - 22 + i * 4, base - hgt + (i + 1) * hgt // 4 + 20], [x + w // 2 + 22 - i * 4, base - hgt + (i + 1) * hgt // 4 + 20]])
                cv2.fillConvexPoly(tree, pts.astype(np.int32), (34, 18, 70), cv2.LINE_AA)
        mask = (tree.sum(2) > 0)[..., None]
        bg = np.where(mask, (bg * 0.55 + tree * 0.45).astype(np.uint8), bg)
        # snow ground behind keyboard
        cv2.rectangle(bg, (0, KEY_TOP + 20), (W, H), (232, 228, 250), -1)
        for x in ([] if self.plain else range(0, W + 80, 80)):
            cv2.circle(bg, (x, KEY_TOP + 20), 46, (232, 228, 250), -1, cv2.LINE_AA)
        shade = np.linspace(0, 1, H - KEY_TOP, dtype=np.float32)[:, None, None]
        bg[KEY_TOP:] = (bg[KEY_TOP:] * (1 - 0.22 * shade) + np.array([120, 90, 190]) * 0.22 * shade).astype(np.uint8)
        self.bg = bg
        # keyboard base
        kb = np.zeros((KEY_H + 30, W, 3), np.uint8)
        kb[:] = (50, 30, 70)
        for m, (a, b) in self.kx.items():
            if not isblack(m):
                rrect(kb, a + 2, 0, b - 2, KEY_H - 10, 14, (252, 249, 242))
                cv2.rectangle(kb, (int(a + 2), 0), (int(b - 2), 18), (252, 249, 242), -1)
                rrect(kb, a + 5, KEY_H - 40, b - 5, KEY_H - 10, 10, (236, 230, 228))
        self.kb_white = kb.copy()
        for m, (a, b) in self.kx.items():
            if isblack(m):
                rrect(kb, a, -20, b, int(KEY_H * 0.6), 10, (42, 28, 62))
                cv2.rectangle(kb, (int(a + 5), 0), (int(a + 9), int(KEY_H * 0.52)), (92, 76, 120), -1)
        self.kb = kb
        # garland wire
        self.wire = []
        n = 17
        for i in range(n):
            x = int((i + 0.5) * W / n)
            yy_ = 34 + 56 * math.sin(math.pi * ((x % (W / 2)) / (W / 2)))
            self.wire.append((x, int(yy_)))

    def key_color(self, m):
        return CANDY[m % 12]

    # ---- per-frame
    def frame(self, t):
        f = self.bg.copy()
        # stars
        for x, y, r, ph, sp in self.stars:
            a = 0.55 + 0.45 * math.sin(t * sp + ph)
            c = int(120 + 135 * a)
            cv2.circle(f, (int(x), int(y)), max(1, int(r * (0.6 + 0.5 * a))), (c, c, min(255, c + 20)), -1, cv2.LINE_AA)
        # garland (Christmas lights): off for plain reels
        if not self.plain:
            pts = np.array(self.wire + [], np.int32)
            cv2.polylines(f, [pts], False, (40, 90, 60), 5, cv2.LINE_AA)
            flash = {}
            for n in self.events:
                dt = t - n['t']
                if 0 <= dt < 0.5:
                    idx = int(np.clip((n['m'] - self.start) / max(1, (self.end - self.start)) * (len(self.wire) - 1), 0, len(self.wire) - 1))
                    flash[idx] = max(flash.get(idx, 0), 1 - dt / 0.5)
            for i, (x, y) in enumerate(self.wire):
                base = 0.55 + 0.25 * math.sin(t * 2.2 + i * 1.3)
                lit = min(1.0, base + flash.get(i, 0) * 0.9)
                b = self.bulb[i % 5]
                gl = self.bglow[i % 5]
                blit(f, gl, x - 26, y + 14 - 26 + 8, alpha=0.55 * lit)
                blit(f, b, x - 16, y, alpha=0.6 + 0.4 * lit)
        # snow
        for x, y, r, v, ph, fr in ([] if self.plain else self.flakes):
            yy_ = (y + v * t) % (H + 20) - 10
            xx_ = (x + 28 * math.sin(t * fr + ph)) % W
            cv2.circle(f, (int(xx_), int(yy_)), int(r), (244, 248, 255), -1, cv2.LINE_AA)
        # glow layer (quarter res)
        gl = np.zeros((H // 4, W // 4, 3), np.float32)
        active = []
        for n in self.events:
            t0, t1 = n['t'], n['t'] + n['dur']
            ytop = KEY_TOP - (t1 - t) * SPEED
            ybot = KEY_TOP - (t0 - t) * SPEED
            if ybot < FALL_TOP - 40 or ytop > KEY_TOP + 2:
                if not (t0 <= t < t1):
                    continue
            if t0 <= t < t1 + 0.02:
                active.append(n)
        # notes
        for n in self.events:
            t0, t1 = n['t'], n['t'] + n['dur']
            ytop = KEY_TOP - (t1 - t) * SPEED
            ybot = KEY_TOP - (t0 - t) * SPEED
            ybot_c = min(ybot, KEY_TOP - 3)
            if ybot < FALL_TOP or ytop > KEY_TOP:
                continue
            ytop = max(ytop, FALL_TOP)
            if ybot_c - ytop < 14:
                ytop = ybot_c - 14
            a, b = self.kx[n['m']]
            col = self.key_color(n['m'])
            pad = 2 if not isblack(n["m"]) else 0
            fade = min(1.0, (ybot_c - FALL_TOP) / 120.0)
            x0, x1 = a + pad, b - pad
            c_dark = tuple(int(c * 0.78) for c in col)
            c_mid = tuple(int(c) for c in col)
            c_hi = tuple(int(c + (255 - c) * 0.45) for c in col)
            layer = f[int(ytop) - 2:int(ybot_c) + 3, int(x0) - 2:int(x1) + 3]
            if layer.size == 0:
                continue
            ov = layer.copy()
            rr = (x1 - x0) * 0.32
            rrect(ov, 2, 2, x1 - x0 + 2, ybot_c - ytop + 2, rr, c_dark)
            rrect(ov, 4, 3, x1 - x0, ybot_c - ytop - 1, rr * 0.9, c_mid)
            rrect(ov, 7, 5, min(x1 - x0 - 3, 7 + (x1 - x0) * 0.28), max(8, ybot_c - ytop - 6), rr * 0.5, c_hi)
            cv2.addWeighted(ov, fade, layer, 1 - fade, 0, layer)
            # label
            if ybot_c - ytop > 52 and (x1 - x0) > 34:
                lab = NAMES[n['m'] % 12]
                key = ('lab', lab, int(x1 - x0))
                if key not in self.chord_sprites:
                    self.chord_sprites[key] = text_sprite(lab, self.fn[34 if (x1 - x0) > 50 else 28], (60, 24, 84, 255), pad=2)
                sp = self.chord_sprites[key]
                blit(f, sp, int((x0 + x1) / 2 - sp.shape[1] / 2), int(ybot_c - sp.shape[0] - 8), alpha=fade)
            gx0, gx1 = int(x0 / 4), int(x1 / 4)
            gy0, gy1 = int(ytop / 4), int(ybot_c / 4)
            if gy1 > gy0:
                gl[max(0, gy0):gy1, gx0:gx1] += np.array(col, np.float32) * 0.9 * fade
        # keyboard
        kb = self.kb_white.copy()
        pressed = {}
        for n in active:
            pressed[n['m']] = n
        # draw pressed white keys
        for m, n in pressed.items():
            if not isblack(m):
                a, b = self.kx[m]
                col = self.key_color(m)
                dt = t - n['t']
                k = min(1.0, dt / 0.06)
                tint = tuple(int(255 - (255 - c) * 0.55 * k) for c in col)
                rrect(kb, a + 2, 6 * k, b - 2, KEY_H - 10, 14, tint)
                cv2.rectangle(kb, (int(a + 2), 0), (int(b - 2), 18), tint, -1)
        kbw = kb.copy()
        # black keys
        for m, (a, b) in self.kx.items():
            if isblack(m):
                dy = 0
                colr = (42, 28, 62)
                if m in pressed:
                    c = self.key_color(m)
                    colr = tuple(int(x * 0.85) for x in c)
                    dy = 6
                rrect(kb, a, -20 + dy, b, int(KEY_H * 0.6) + dy, 10, colr)
                if m not in pressed:
                    cv2.rectangle(kb, (int(a + 5), 0), (int(a + 9), int(KEY_H * 0.52)), (92, 76, 120), -1)
        # key labels on pressed white keys
        for m, n in pressed.items():
            if not isblack(m):
                a, b = self.kx[m]
                lab = NAMES[m % 12]
                key = ('klab', lab)
                if key not in self.chord_sprites:
                    self.chord_sprites[key] = text_sprite(lab, self.fn[40], (90, 40, 110, 255), pad=2)
                sp = self.chord_sprites[key]
                blit(kb, sp, int((a + b) / 2 - sp.shape[1] / 2), KEY_H - 90)
        ky = KEY_TOP
        f[ky:ky + KEY_H + 30] = kb[:H - ky] if ky + KEY_H + 30 <= H else kb[:H - ky]
        # key-top glow + sparks
        for n in self.events:
            dt = t - n['t']
            if 0 <= dt < 0.7:
                a, b = self.kx[n['m']]
                cx = int((a + b) / 2)
                col = n['m'] % 12
                g = self.glow[col]
                blit(f, g, cx - 46, ky - 40, alpha=max(0.0, 1 - dt / 0.7) * 0.9)
                rng = np.random.default_rng(int(n['t'] * 1000) + n['m'])
                for i in range(7):
                    ang = rng.uniform(-2.5, -0.64)
                    sp = rng.uniform(140, 380)
                    px = cx + math.cos(ang) * sp * dt
                    py = ky - 8 + math.sin(ang) * sp * dt + 520 * dt * dt
                    r = max(1, int(7 * (1 - dt / 0.7)))
                    cc = tuple(int(c + (255 - c) * 0.5) for c in self.key_color(n['m']))
                    if i % 3 == 0:
                        cv2.drawMarker(f, (int(px), int(py)), (255, 255, 255), cv2.MARKER_STAR, r * 3, 2, cv2.LINE_AA)
                    else:
                        cv2.circle(f, (int(px), int(py)), r, cc, -1, cv2.LINE_AA)
        # glow add
        glb = cv2.GaussianBlur(gl, (0, 0), 9)
        glb = cv2.resize(glb, (W, H), interpolation=cv2.INTER_LINEAR)
        f[:] = np.clip(f.astype(np.float32) + glb * 0.55, 0, 255).astype(np.uint8)
        # header: title + hook
        pop = 1.0 if self.song.get('static_hook') else min(1.0, t / 0.35)
        sc = 0.5 + 0.5 * pop + 0.12 * math.sin(math.pi * pop) if pop < 1 else 1.0
        hk = self.hook
        if sc != 1.0:
            hk = cv2.resize(hk, (max(2, int(hk.shape[1] * sc)), max(2, int(hk.shape[0] * sc))), interpolation=cv2.INTER_AREA)
        pill_w = max(self.title.shape[1] + 150, 520)
        if self.plain and self.sub is not None:
            pill_w = max(pill_w, self.sub.shape[1] + 180)
        pill = f[150:290, (W - pill_w) // 2:(W + pill_w) // 2]
        ov = pill.copy()
        rrect(ov, 0, 0, pill_w - 1, 138, 62, (92, 44, 130))
        cv2.addWeighted(ov, 0.72, pill, 0.28, 0, pill)
        blit(f, self.tree, (W - pill_w) // 2 + 26, 150 + 34)
        blit(f, self.tree, (W + pill_w) // 2 - 26 - self.tree.shape[1], 150 + 34)
        blit(f, self.title, (W - self.title.shape[1]) // 2, 150 + 8)
        if self.sub is not None:
            blit(f, self.sub, (W - self.sub.shape[1]) // 2, 150 + 76)
        blit(f, hk, (W - hk.shape[1]) // 2, 305 + (self.hook.shape[0] - hk.shape[0]) // 2)
        # captions / chord label
        cur = None
        for (a, b, tx) in self.caps:
            if a <= t < b:
                cur = (a, tx)
        if cur is not None:
            key = ('cap', cur[1])
            if key not in self.chord_sprites:
                self.chord_sprites[key] = text_sprite(cur[1], self.fn[64], (255, 255, 255, 255), stroke=5, stroke_fill=(70, 30, 110, 255))
            sp = self.chord_sprites[key]
            k = min(1.0, (t - cur[0]) / 0.18)
            s2 = 0.8 + 0.2 * k + (0.1 * math.sin(math.pi * k))
            sp2 = cv2.resize(sp, (int(sp.shape[1] * s2), int(sp.shape[0] * s2)), interpolation=cv2.INTER_AREA)
            blit(f, sp2, (W - sp2.shape[1]) // 2, 552 - sp2.shape[0] // 2)
        # footer: snowman, gift, brand
        beat = abs(math.sin(t * math.pi * 2 * 1.1))
        yb = KEY_TOP + KEY_H + 10
        if not self.plain:
            blit(f, self.sn, 40, yb - 8 - int(10 * beat))
            blit(f, self.gift, W - 40 - 120, yb + 40 - int(8 * beat))
        pw = self.brand.shape[1] + 70
        ov = f[yb + 56:yb + 56 + 84, (W - pw) // 2:(W + pw) // 2].copy()
        rrect(ov, 0, 0, pw - 1, 83, 40, (92, 44, 130))
        f[yb + 56:yb + 56 + 84, (W - pw) // 2:(W + pw) // 2] = ov
        blit(f, self.brand, (W - self.brand.shape[1]) // 2, yb + 56 + 16)
        # end card pill
        te = self.dur - t
        if te < 2.4:
            k = min(1.0, (2.4 - te) / 0.3)
            sw = self.save.shape[1] + 200
            x0 = (W - sw) // 2; y0 = FALL_TOP + 40
            sub = f[y0:y0 + 86, x0:x0 + sw]
            ov = sub.copy()
            rrect(ov, 0, 0, sw - 1, 85, 42, (255, 226, 96))
            cv2.addWeighted(ov, 0.95 * k, sub, 1 - 0.95 * k, 0, sub)
            blit(f, self.bookmark, x0 + 22, y0 + 20, alpha=k)
            blit(f, self.save, x0 + 82, y0 + 18, alpha=k)
            blit(f, self.sparkle, x0 + sw - 84, y0 + 14 + int(4 * math.sin(t * 8)), alpha=k)
        return f


def _render_chunk(args):
    song, a, b, path = args
    sc = Scene(song)
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '27', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-g', '30', path],
                         stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(sc.frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    return path


def render_video(song, audio_wav, out, workers=2, preview=None):
    n = int(song['duration'] * FPS)
    tmp = tempfile.mkdtemp(prefix='reel_', dir=os.environ.get('REEL_TMP', '/tmp/claude-0'))
    cuts = [round(n * i / workers) for i in range(workers + 1)]
    jobs = [(song, cuts[i], cuts[i + 1], f'{tmp}/p{i}.mp4') for i in range(workers)]
    with Pool(workers) as pool:
        parts = pool.map(_render_chunk, jobs)
    with open(f'{tmp}/list.txt', 'w') as fh:
        for p in parts:
            fh.write(f"file '{p}'\n")
    subprocess.check_call(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', '-i', audio_wav,
                           '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=8', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest',
                           '-movflags', '+faststart', out])
    shutil.rmtree(tmp, ignore_errors=True)
