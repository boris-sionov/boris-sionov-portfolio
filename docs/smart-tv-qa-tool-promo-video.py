"""Render the Smart TV QA Management Tool promo video (1920x1080, 30fps)."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = "/Users/borissionov/Privet/Projects/boris-sionov-portfolio"
SRC = "/Users/borissionov/Privet/Projects/_smart-tv-qa-media/smart-tv-qa-tool-promo-2026-09/smart-tv-qa-tool-demo.mp4"
ART = f"{ROOT}/img/projects/illustrations/smart-tv-tool-status-dark.webp"
OUT = sys.argv[1] if len(sys.argv) > 1 else "out.mp4"
PREVIEW = sys.argv[2:]  # optional list of seconds to dump as PNG instead of encoding
W, H, FPS = 1920, 1080, 30

BG = (7, 7, 22); CARD = (18, 18, 43); SOFT = (13, 13, 34)
TEXT = (247, 245, 255); MUTED = (170, 169, 194)
VIOLET = (139, 92, 246); CYAN = (103, 232, 249); PINK = (232, 121, 249)
LINE = (255, 255, 255, 26)

AV = "/System/Library/Fonts/Avenir Next.ttc"
def F(size, w="bold"):
    return ImageFont.truetype(AV, size, index={"bold": 0, "demi": 2, "med": 5, "reg": 7, "heavy": 8}[w])

# ---------- easing / helpers ----------
NARRATED = bool(os.environ.get("VO_DURS"))
def LT(silent, narrated): return narrated if NARRATED else silent

# Optional burned-in captions from an SRT file (CAPTIONS=path).
def _srt(path):
    import re
    cues = []
    for block in open(path).read().strip().split("\n\n"):
        ln = block.splitlines()
        m = re.findall(r"(\d+):(\d+):(\d+),(\d+)", ln[1])
        a, b = [int(h) * 3600 + int(mi) * 60 + int(se) + int(ms) / 1000 for h, mi, se, ms in m]
        cues.append((a, b, " ".join(ln[2:])))
    return cues
CUES = _srt(os.environ["CAPTIONS"]) if os.environ.get("CAPTIONS") else []
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def lerp(a, b, t): return a + (b - a) * t

def with_alpha(img, a):
    if a >= 0.999: return img
    img = img.copy()
    alpha = img.getchannel("A").point(lambda v: int(v * a))
    img.putalpha(alpha)
    return img

def put(frame, img, x, y, a=1.0, scale=1.0):
    if a <= 0.003: return
    if scale != 1.0:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS)
    frame.alpha_composite(with_alpha(img, a), (int(round(x)), int(round(y))))

_tcache = {}
def text(s, size, color=TEXT, w="bold", spacing=0, line_h=1.18):
    key = (s, size, color, w, spacing)
    if key in _tcache: return _tcache[key]
    font = F(size, w)
    lines = s.split("\n")
    asc, desc = font.getmetrics()
    lh = int(size * line_h)
    widths = []
    for ln in lines:
        if spacing:
            widths.append(sum(font.getlength(c) + spacing for c in ln) - spacing)
        else:
            widths.append(font.getlength(ln))
    img = Image.new("RGBA", (int(max(widths)) + 8, lh * (len(lines) - 1) + asc + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        y = i * lh
        if spacing:
            x = 0
            for c in ln:
                d.text((x, y), c, font=font, fill=color); x += font.getlength(c) + spacing
        else:
            d.text((0, y), ln, font=font, fill=color)
    _tcache[key] = img
    return img

def gradient_text(s, size, c1=CYAN, c2=VIOLET, w="bold"):
    mask = text(s, size, (255, 255, 255), w).getchannel("A")
    grad = Image.new("RGBA", mask.size)
    gd = ImageDraw.Draw(grad)
    for x in range(mask.width):
        t = x / max(1, mask.width - 1)
        gd.line([(x, 0), (x, mask.height)], fill=tuple(int(lerp(c1[i], c2[i], t)) for i in range(3)) + (255,))
    grad.putalpha(mask)
    return grad

def rounded(size, r, fill, outline=None, width=2, dashed=False):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=fill, outline=None if dashed else outline, width=width)
    if dashed and outline:
        step, x0, y0, x1, y1 = 14, r, 0, size[0] - r, size[1] - 1
        for x in range(x0, x1, step):
            d.line([(x, 0), (min(x + 7, x1), 0)], fill=outline, width=width)
            d.line([(x, y1), (min(x + 7, x1), y1)], fill=outline, width=width)
        for y in range(r, size[1] - r, step):
            d.line([(0, y), (0, min(y + 7, size[1] - r))], fill=outline, width=width)
            d.line([(size[0] - 1, y), (size[0] - 1, min(y + 7, size[1] - r))], fill=outline, width=width)
    return img

def glow(size, color, radius, strength=1.0):
    pad = radius * 3
    img = Image.new("RGBA", (size[0] + pad * 2, size[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle([pad, pad, pad + size[0], pad + size[1]], 30, fill=color + (int(255 * strength),))
    return img.filter(ImageFilter.GaussianBlur(radius)), pad

def chip(label, color=MUTED, size=24, border=(255, 255, 255, 40), fill=(18, 18, 43, 230), dot=None):
    t = text(label, size, color, "demi")
    pad_x = 22 + (22 if dot else 0)
    img = rounded((t.width + pad_x + 18, int(size * 2.1)), int(size * 1.05), fill, border, 2)
    if dot:
        cy = img.height // 2
        ImageDraw.Draw(img).ellipse([22, cy - 6, 34, cy + 6], fill=dot)
    img.alpha_composite(t, (pad_x, (img.height - t.height) // 2 + 3))
    return img

# ---------- background (oversized so it can drift) ----------
def make_bg():
    bw, bh = W + 240, H + 160
    bg = Image.new("RGBA", (bw, bh), BG + (255,))
    layer = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([bw - 900, -500, bw + 300, 600], fill=(107, 70, 255, 70))
    d.ellipse([-500, bh - 650, 500, bh + 250], fill=(34, 211, 238, 30))
    d.ellipse([bw // 2 - 300, bh // 2 - 200, bw // 2 + 300, bh // 2 + 200], fill=(139, 92, 246, 14))
    bg.alpha_composite(layer.filter(ImageFilter.GaussianBlur(160)))
    grid = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, bw, 80): gd.line([(x, 0), (x, bh)], fill=(255, 255, 255, 7))
    for y in range(0, bh, 80): gd.line([(0, y), (bw, y)], fill=(255, 255, 255, 7))
    # fade grid toward edges
    m = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(m).ellipse([bw * .1, bh * .05, bw * .9, bh * .95], fill=255)
    grid.putalpha(ImageChops.multiply(grid.getchannel("A"), m.filter(ImageFilter.GaussianBlur(200))))
    bg.alpha_composite(grid)
    return bg

BGIMG = make_bg()
def background(t):
    ox = 120 + 100 * math.sin(t * 0.12)
    oy = 80 + 60 * math.cos(t * 0.09)
    return BGIMG.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))

# ---------- footage ----------
def load_seg(start, end):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-to", str(end), "-i", SRC,
           "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = 1024 * 720 * 3
    return [Image.frombytes("RGB", (1024, 720), raw[i:i + n]) for i in range(0, len(raw) - n + 1, n)]

WIN_W, WIN_H = 1180, 830
WIN_X, WIN_Y = 690, 125
WIN_MASK = Image.new("L", (WIN_W, WIN_H), 0)
ImageDraw.Draw(WIN_MASK).rounded_rectangle([0, 0, WIN_W - 1, WIN_H - 1], 22, fill=255)
WIN_GLOW, WIN_GPAD = glow((WIN_W, WIN_H), (109, 74, 255), 60, .55)
WIN_BORDER = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
ImageDraw.Draw(WIN_BORDER).rounded_rectangle([0, 0, WIN_W - 1, WIN_H - 1], 22, outline=(167, 139, 250, 110), width=2)

class Chapter:
    def __init__(self, n, kicker, title, desc, segs, crop0, crop1, chips):
        self.n, self.kicker, self.title, self.desc = n, kicker, title, desc
        self.segs, self.crop0, self.crop1, self.chips = segs, crop0, crop1, chips
        self.frames = None
        # timeline of (frames list index) with speed
        self.dur = sum((e - s) / sp for s, e, sp in segs) + 0.5  # +0.5s hold on last frame
    def load(self):
        if self.frames is None:
            self.frames = [(load_seg(s, e), sp) for s, e, sp in self.segs]
    def free(self): self.frames = None
    def frame_at(self, t, dur):
        footage = self.dur - 0.5
        if dur - 0.6 > footage: t *= footage / (dur - 0.6)  # slow footage to fill longer narration
        for frames, sp in self.frames:
            d = len(frames) / FPS / sp
            if t < d:
                return frames[min(len(frames) - 1, int(t * sp * FPS))]
            t -= d
        return self.frames[-1][0][-1]

def crop_rect(c0, c1, p):
    x = lerp(c0[0], c1[0], p); y = lerp(c0[1], c1[1], p); w = lerp(c0[2], c1[2], p)
    w = min(w, 720 * WIN_W / WIN_H); h = w * WIN_H / WIN_W
    x = clamp(x, 0, 1024 - w); y = clamp(y, 0, 720 - h)
    return (x, y, x + w, y + h)

TOTAL_CH = 5
def draw_chapter(fr, ch, t, dur):
    ch.load()
    a_in = ease(t / 0.55); a_out = 1 - ease((t - (dur - 0.4)) / 0.4)
    a = min(a_in, a_out)
    # window
    rise = (1 - a_in) * 40
    put(fr, WIN_GLOW, WIN_X - WIN_GPAD, WIN_Y - WIN_GPAD + rise, a * 0.9)
    src = ch.frame_at(t, dur)
    p = ease_io(t / dur)
    win = src.resize((WIN_W, WIN_H), Image.LANCZOS, box=crop_rect(ch.crop0, ch.crop1, p)).convert("RGBA")
    win.putalpha(WIN_MASK)
    win.alpha_composite(WIN_BORDER)
    put(fr, win, WIN_X, WIN_Y + rise, a)
    # left column text
    x0 = 110
    put(fr, text(f"{ch.n:02d}", 150, (255, 255, 255, 18), "heavy"), x0 - 8, 180 + (1 - ease((t - .05) / .5)) * 30, a)
    put(fr, text(ch.kicker.upper(), 22, CYAN, "bold", spacing=3), x0, 380 + (1 - ease((t - .1) / .5)) * 24, a)
    put(fr, text(ch.title, 60, TEXT, "bold", line_h=1.1), x0, 420 + (1 - ease((t - .18) / .5)) * 24, min(a_out, ease((t - .18) / .5)))
    ty = 420 + text(ch.title, 60, TEXT, "bold", line_h=1.1).height + 22
    put(fr, text(ch.desc, 28, MUTED, "med", line_h=1.45), x0, ty + (1 - ease((t - .3) / .5)) * 24, min(a_out, ease((t - .3) / .5)))
    cy = ty + text(ch.desc, 28, MUTED, "med", line_h=1.45).height + 34
    cx = x0
    for i, c in enumerate(ch.chips):
        img = chip(c, MUTED, 20)
        put(fr, img, cx, cy + (1 - ease((t - .45 - i * .08) / .4)) * 16, min(a_out, ease((t - .45 - i * .08) / .4)))
        cx += img.width + 10
    # chapter progress rail
    ry = 930 if CUES else 990
    for i in range(TOTAL_CH):
        rx = x0 + i * 92
        ImageDraw.Draw(fr).rounded_rectangle([rx, ry, rx + 80, ry + 5], 3, fill=(255, 255, 255, int(30 * a)))
        if i + 1 < ch.n: fill = 1.0
        elif i + 1 == ch.n: fill = clamp(t / dur)
        else: fill = 0
        if fill > 0:
            ImageDraw.Draw(fr).rounded_rectangle([rx, ry, rx + max(6, int(80 * fill)), ry + 5], 3, fill=CYAN + (int(255 * a),))

_capcache = {}
def caption_img(t):
    if t not in _capcache:
        tx = text(t, 38, (255, 255, 255), "demi")
        box = rounded((tx.width + 56, 70), 16, (5, 5, 16, 205), (255, 255, 255, 28), 1)
        box.alpha_composite(tx, (28, (70 - tx.height) // 2 + 4))
        _capcache[t] = box
    return _capcache[t]

# ---------- scenes ----------
def s_intro(fr, t, dur):
    a_out = 1 - ease((t - (dur - 0.45)) / 0.45)
    art = ART_IMG
    s = lerp(1.06, 1.0, ease(t / dur))
    aw, ah = int(900 * s), int(600 * s)
    ai = ease(t / 0.9)
    put(fr, ART_GLOW, 930 - ART_GPAD, 240 - ART_GPAD + (1 - ai) * 50, min(ai, a_out) * .8)
    img = art.resize((aw, ah), Image.LANCZOS)
    m = Image.new("L", (aw, ah), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, aw - 1, ah - 1], 28, fill=255)
    img.putalpha(m)
    put(fr, img, 930 + (900 - aw) / 2, 240 + (600 - ah) / 2 + (1 - ai) * 50, min(ai, a_out))
    def el(im, x, y, d):
        k = ease((t - d) / 0.6)
        put(fr, im, x, y + (1 - k) * 30, min(k, a_out))
    el(text("PROJECT 02  ·  INTERNAL TOOLING", 22, CYAN, "bold", spacing=3), 110, 300, .2)
    el(text("Smart TV QA", 80, TEXT, "bold"), 104, 350, .35)
    el(gradient_text("Management Tool", 80), 104, 440, .5)
    el(text("One native desktop workspace for\nLG webOS, Android TV and Samsung Tizen.", 32, MUTED, "med", line_h=1.4), 110, 580, .75)
    cx = 110
    for i, c in enumerate(["Tauri 2", "Angular 18", "Rust", "TypeScript"]):
        im = chip(c, TEXT, 22)
        el(im, cx, 720, 1.0 + i * .1); cx += im.width + 12

def s_problem(fr, t, dur):
    a_out = 1 - ease((t - (dur - 0.45)) / 0.45)
    def el(im, x, y, d, dy=30):
        k = ease((t - d) / 0.6)
        put(fr, im, x, y + (1 - k) * dy, min(k, a_out))
    h1 = text("Three TV platforms.", 64, TEXT, "bold")
    h2 = text("Three different toolchains.", 64, MUTED, "bold")
    el(h1, (W - h1.width) / 2, 170, 0)
    el(h2, (W - h2.width) / 2, 250, .25)
    cw, gap = 500, 40
    x0 = (W - (cw * 3 + gap * 2)) / 2
    for i, card in enumerate(PROBLEM_CARDS):
        x = x0 + i * (cw + gap)
        el(card, x, 420, .6 + i * .2)
    k = ease((t - (dur - 4.2)) / 0.7)
    # unifying bar under the cards
    bw = int((cw * 3 + gap * 2) * k)
    if bw > 4:
        bar = Image.new("RGBA", (bw, 6), (0, 0, 0, 0))
        bd = ImageDraw.Draw(bar)
        for x in range(bw):
            tt = x / max(1, cw * 3 + gap * 2)
            bd.line([(x, 0), (x, 6)], fill=tuple(int(lerp(CYAN[j], VIOLET[j], tt)) for j in range(3)) + (255,))
        put(fr, bar, x0, 745, a_out)
    one = gradient_text("One workspace for all of them.", 56)
    el(one, (W - one.width) / 2, 800, dur - 3.8)

def make_problem_cards():
    out = []
    for name, tools, pkg in [("LG webOS", "SSH  ·  Luna  ·  SFTP", "IPK"), ("Android TV", "ADB", "APK"), ("Samsung Tizen", "SDB", "WGT")]:
        c = rounded((500, 270), 24, CARD + (235,), (255, 255, 255, 30), 2)
        c.alpha_composite(chip(pkg, CYAN, 20, border=(103, 232, 249, 80), fill=(103, 232, 249, 18)), (36, 36))
        c.alpha_composite(text(name, 44, TEXT, "bold"), (36, 110))
        c.alpha_composite(text(tools, 25, MUTED, "med"), (36, 180))
        out.append(c)
    return out

def s_tizen(fr, t, dur):
    a_out = 1 - ease((t - (dur - 0.45)) / 0.45)
    def el(im, x, y, d, dy=30):
        k = ease((t - d) / 0.6)
        put(fr, im, x, y + (1 - k) * dy, min(k, a_out))
    el(text("SAMSUNG TIZEN", 22, CYAN, "bold", spacing=3), 110, 220, 0)
    el(text("Signed builds, handled end to end.", 64, TEXT, "bold"), 110, 260, .15)
    el(text("The tool rebuilds the WGT, reads the TV's DUID and picks a distributor certificate that actually covers that device.", 28, MUTED, "med"), 110, 355, .3)
    steps = [("01", "Rebuild WGT", "Unpack the double-\npackaged widget"), ("02", "Apply artwork", "Environment and\nversion icons"),
             ("03", "Read TV DUID", "Identify the exact\ntarget device"), ("04", "Match certificate", "Distributor profile\nthat covers it"),
             ("05", "Sign & install", "Push the signed\nbuild over SDB")]
    nw, gap = 300, 42
    x0 = (W - (nw * 5 + gap * 4)) / 2
    y = 580
    d = ImageDraw.Draw(fr)
    # connecting line grows
    t0, span = 1.4, max(2.6, dur - 4.0)
    lp = ease_io((t - t0) / span)
    lx0, lx1 = x0 + nw / 2, x0 + 4 * (nw + gap) + nw / 2
    if lp > 0:
        d.line([(lx0, y - 40), (lerp(lx0, lx1, lp), y - 40)], fill=VIOLET + (int(200 * a_out),), width=3)
        px = lerp(lx0, lx1, lp)
        put(fr, DOT_GLOW, px - DOT_GLOW.width / 2, y - 40 - DOT_GLOW.height / 2, a_out)
    for i, (num, title, desc) in enumerate(steps):
        x = x0 + i * (nw + gap)
        on = t > t0 + span * (i / 4) * 0.98
        k = ease((t - (t0 + span * i / 4 * .9)) / .5)
        node = TIZEN_ON[i] if on else TIZEN_OFF[i]
        cxn = x + nw / 2
        r = 11
        d.ellipse([cxn - r, y - 40 - r, cxn + r, y - 40 + r], fill=(CYAN if on else (60, 60, 90)) + (int(255 * a_out),))
        put(fr, node, x, y + (1 - k) * 30, min(max(k, .0), a_out))

def make_tizen_nodes():
    on, off = [], []
    steps = [("01", "Rebuild WGT", "Unpack the double-\npackaged widget"), ("02", "Apply artwork", "Environment and\nversion icons"),
             ("03", "Read TV DUID", "Identify the exact\ntarget device"), ("04", "Match certificate", "Distributor profile\nthat covers it"),
             ("05", "Sign & install", "Push the signed\nbuild over SDB")]
    for num, title, desc in steps:
        for active, lst in ((True, on), (False, off)):
            c = rounded((300, 260), 22, (22, 22, 52, 240) if active else CARD + (235,), (103, 232, 249, 150) if active else (255, 255, 255, 30), 2)
            c.alpha_composite(text(num, 22, CYAN if active else MUTED, "bold", spacing=2), (28, 28))
            c.alpha_composite(text(title, 32, TEXT, "bold"), (28, 72))
            c.alpha_composite(text(desc, 23, MUTED, "med", line_h=1.4), (28, 130))
            lst.append(c)
    return on, off

def s_arch(fr, t, dur):
    a_out = 1 - ease((t - (dur - 0.45)) / 0.45)
    def el(im, x, y, d, dy=30):
        k = ease((t - d) / 0.6)
        put(fr, im, x, y + (1 - k) * dy, min(k, a_out))
    el(text("UNDER THE HOOD", 22, CYAN, "bold", spacing=3), 110, 150, 0)
    el(text("Angular on top. Rust underneath.", 64, TEXT, "bold"), 110, 190, .15)
    d = ImageDraw.Draw(fr)
    # left stack of 3 layer nodes, right column of platforms
    layers = ARCH_LAYERS
    lx, ly0, lgap = 110, 360, 26
    for i, node in enumerate(layers):
        y = ly0 + i * (node.height + lgap)
        el(node, lx, y, LT(.4, 1.2) + i * LT(.25, 1.4))
        if i < 2:
            k = ease((t - (LT(.7, 1.6) + i * LT(.25, 1.4))) / .4)
            if k > 0:
                x = lx + node.width / 2
                d.line([(x, y + node.height + 2), (x, y + node.height + 2 + (lgap - 4) * k)], fill=VIOLET + (int(230 * a_out),), width=3)
    # fan out lines from Rust node to platforms
    rust_y = ly0 + 2 * (layers[0].height + lgap) + layers[0].height / 2
    sx = lx + layers[0].width
    px = 1180
    for i, node in enumerate(ARCH_PLATS):
        py = 360 + i * (node.height + 22)
        k = ease_io((t - (LT(1.4, 5.0) + i * LT(.2, .3))) / .6)
        if k > 0:
            ey = py + node.height / 2
            pts = []
            for j in range(41):
                u = j / 40 * k
                bx = lerp(sx, px, u)
                by = lerp(rust_y, ey, ease_io(u))
                pts.append((bx, by))
            d.line(pts, fill=(CYAN if i < 3 else PINK) + (int(200 * a_out),), width=3)
        el(node, px, py, LT(1.7, 5.3) + i * LT(.2, .3), dy=0)

def make_arch():
    layers = []
    for kick, title, desc in [("INTERFACE", "Angular 18 workspace", "Platform, device, app, QA action"),
                              ("DESKTOP BRIDGE", "Tauri 2 invoke layer", "No CLI calls from the UI"),
                              ("BACKEND", "Rust command plugins", "Processes, packages, files, events")]:
        c = rounded((720, 150), 20, CARD + (240,), (167, 139, 250, 90), 2)
        c.alpha_composite(text(kick, 18, CYAN, "bold", spacing=2), (30, 22))
        c.alpha_composite(text(title, 32, TEXT, "bold"), (30, 50))
        c.alpha_composite(text(desc, 22, MUTED, "med"), (30, 100))
        layers.append(c)
    plats = []
    for name, tools, planned in [("LG webOS", "SSH · Luna · SFTP · PTY", False), ("Android TV", "ADB", False),
                                 ("Samsung Tizen", "SDB", False), ("VIDAA", "MQTT over TLS · researched", True)]:
        c = rounded((630, 100), 18, SOFT + (240,), (232, 121, 249, 150) if planned else (255, 255, 255, 36), 2, dashed=planned)
        c.alpha_composite(text(name, 30, TEXT, "bold"), (28, 16))
        c.alpha_composite(text(tools, 21, MUTED, "med"), (28, 58))
        st = chip("Planned" if planned else "Supported", PINK if planned else CYAN, 18,
                  border=((232, 121, 249, 90) if planned else (103, 232, 249, 90)), fill=(0, 0, 0, 0))
        c.alpha_composite(st, (630 - st.width - 24, (100 - st.height) // 2))
        plats.append(c)
    return layers, plats

def s_outro(fr, t, dur):
    a_out = 1 - ease((t - (dur - 0.6)) / 0.6)
    def el(im, y, d, dy=30):
        k = ease((t - d) / 0.7)
        put(fr, im, (W - im.width) / 2, y + (1 - k) * dy, min(k, a_out))
    el(text("Smart TV QA", 96, TEXT, "bold"), 250, 0)
    el(gradient_text("Management Tool", 96), 355, .15)
    row = []
    for name, planned in [("LG webOS", False), ("Android TV", False), ("Samsung Tizen", False), ("VIDAA · planned", True)]:
        row.append(chip(name, PINK if planned else TEXT, 24, dot=PINK if planned else CYAN,
                        border=(232, 121, 249, 110) if planned else (255, 255, 255, 50)))
    total = sum(r.width for r in row) + 14 * (len(row) - 1)
    x = (W - total) / 2
    for i, r in enumerate(row):
        k = ease((t - .45 - i * .1) / .5)
        put(fr, r, x, 540 + (1 - k) * 20, min(k, a_out)); x += r.width + 14
    el(text("Boris Sionov  ·  QA Lead & Automation Engineer", 32, TEXT, "demi"), 700, .9)

# ---------- assets ----------
ART_IMG = Image.open(ART).convert("RGBA").resize((900, 600), Image.LANCZOS)
ART_GLOW, ART_GPAD = glow((900, 600), (109, 74, 255), 70, .6)
PROBLEM_CARDS = make_problem_cards()
TIZEN_ON, TIZEN_OFF = make_tizen_nodes()
ARCH_LAYERS, ARCH_PLATS = make_arch()
_dg = Image.new("RGBA", (80, 80), (0, 0, 0, 0)); ImageDraw.Draw(_dg).ellipse([28, 28, 52, 52], fill=CYAN + (255,))
DOT_GLOW = Image.alpha_composite(_dg.filter(ImageFilter.GaussianBlur(12)), _dg.filter(ImageFilter.GaussianBlur(2)))

CHAPTERS = [
    Chapter(1, "Install", "Push a build\nto the TV", "Pick the IPK and install it on the\nselected LG TV with live progress.",
            [(0.3, 1.6, 1.0), (2.0, 5.9, 2.0)], (0, 0, 1024), (230, 250, 560), ["LG webOS", "IPK"]),
    Chapter(2, "Build identity", "Know which build\nyou're testing", "Environment artwork is applied\nautomatically, so a PreProd build\nis obvious at a glance.",
            [(5.9, 6.9, 1.0), (7.0, 9.2, 1.0)], (230, 250, 560), (0, 150, 600), ["PreProd", "Versions"]),
    Chapter(3, "App inventory", "Every app on\nthe TV, listed", "Developer builds and store apps,\nwith versions and package IDs.",
            [(24.4, 27.2, 1.0)], (0, 120, 900), (0, 170, 760), ["Developer", "Store"]),
    Chapter(4, "Lifecycle", "Launch, kill,\nstress, inspect", "The full app lifecycle from one\nrow of controls, for any app.",
            [(27.8, 29.3, 1.0), (13.4, 15.0, 1.0)], (300, 150, 724), (440, 170, 584), ["Launch", "Kill", "Stress", "Inspect"]),
    Chapter(5, "Clean up", "Uninstall with\na confirmation", "Remove a build safely, then the\napp list refreshes from the TV.",
            [(15.0, 17.8, 1.0)], (200, 120, 700), (230, 170, 600), ["Remove", "Refresh"]),
]

SCENES = [(s_intro, 5.0), (s_problem, 5.8)]
for ch in CHAPTERS:
    SCENES.append((lambda fr, t, dur, ch=ch: draw_chapter(fr, ch, t, dur), ch.dur))
SCENES += [(s_tizen, 5.6), (s_arch, 5.4), (s_outro, 4.8)]
# With narration, each scene lasts at least as long as its voice line (0.5s lead-in, 0.7s tail).
if os.environ.get("VO_DURS"):
    vo = json.load(open(os.environ["VO_DURS"]))
    SCENES = [(fn, max(d, v + 1.2)) for (fn, d), v in zip(SCENES, vo)]
TOTAL = sum(d for _, d in SCENES)

def render(gt):
    fr = background(gt).copy()
    acc = 0
    for i, (fn, dur) in enumerate(SCENES):
        if gt < acc + dur or i == len(SCENES) - 1:
            active = CHAPTERS[i - 2] if 2 <= i < 2 + len(CHAPTERS) else None
            for ch in CHAPTERS:
                if ch is not active: ch.free()
            fn(fr, gt - acc, dur)
            break
        acc += dur
    for a, b, t in CUES:
        if a <= gt < b:
            k = min(clamp((gt - a) / 0.12), clamp((b - gt) / 0.12))
            put(fr, caption_img(t), (W - caption_img(t).width) / 2, 978, k)
            break
    # global fade in/out
    fade = min(ease(gt / 0.5), 1 - ease((gt - (TOTAL - 0.5)) / 0.5))
    rgb = fr.convert("RGB")
    if fade < 1: rgb = Image.blend(Image.new("RGB", (W, H), BG), rgb, fade)
    return rgb

if __name__ == "__main__":
    print(f"total {TOTAL:.2f}s", file=sys.stderr)
    if PREVIEW:
        for s in PREVIEW:
            render(float(s)).save(f"{OUT}_{s}.png")
        sys.exit()
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT],
                           stdin=subprocess.PIPE)
    n = int(TOTAL * FPS)
    for i in range(n):
        enc.stdin.write(render(i / FPS).tobytes())
        if i % 150 == 0: print(f"{i}/{n}", file=sys.stderr)
    enc.stdin.close(); enc.wait()
