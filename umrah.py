#!/usr/bin/env python3
"""Render the "frequently used phrases during Umrah" reel from a talking-head clip.

Usage: python3 umrah.py SOURCE.MOV OUT.mp4 FONT_DIR [--grade-ref REF.MOV]

Only the stretches where the speaker looks into the camera and speaks are kept (pauses and the
moments he reads from his phone are cut). Each phrase gets a themed emoji scene above the head and
a karaoke subtitle panel (Arabic with harakat, transliteration, Russian) below it, all inside the
Instagram Reels safe zone; the speaker is re-framed so his face sits on the vertical centre line.
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

args = sys.argv[1:]
GRADE_REF = None
if "--grade-ref" in args:
    i = args.index("--grade-ref"); GRADE_REF = args[i + 1]; del args[i:i + 2]
SRC, OUT, FONT_DIR = args[0], args[1], args[2]
W, H, FPS, SR = 1080, 1920, 30, 48000
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(os.path.dirname(os.path.abspath(OUT)), ".umrah_tmp")
os.makedirs(TMP, exist_ok=True)

# ---------------------------------------------------------------- content (source-video seconds)
# clips: (start, end) kept from the source, trimmed to frames where he looks straight into the camera; speech = (start, end) of the phrase; words = start of each word
INTRO = dict(clip=(0.12, 3.50), speech=(0.42, 2.54),
             ru_words=[("Часто", 0.42), ("используемые", 0.62), ("слова", 1.26), ("во", 1.86), ("время", 1.95),
                       ("Умры", 2.14)],
             ar="كَلِمَاتٌ تُسْتَخْدَمُ كَثِيرًا فِي الْعُمْرَةِ")
PHRASES = [
    dict(clip=(3.99, 6.45), speech=(4.29, 5.37), scene="entrance",
         ar=["أَيْنَ", "مَدْخَلُ", "الْحَرَمِ؟"], at=[4.29, 4.55, 4.82],
         tr="Айна мадхалю ль-харам?", ru="Где вход в Харам?"),
    dict(clip=(10.89, 13.06), speech=(11.19, 11.96), scene="safa",
         ar=["أَيْنَ", "الصَّفَا؟"], at=[11.19, 11.45], tr="Айна ас-Сафа?", ru="Где Сафа?"),
    dict(clip=(13.40, 15.10), speech=(13.70, 14.49), scene="marwa",
         ar=["أَيْنَ", "الْمَرْوَةُ؟"], at=[13.70, 13.95], tr="Айна аль-Марва?", ru="Где Марва?"),
    dict(clip=(19.62, 21.85), speech=(19.92, 20.94), scene="wudu",
         ar=["أَيْنَ", "مَكَانُ", "الْوُضُوءِ؟"], at=[19.92, 20.08, 20.32],
         tr="Айна макану ль-вуду?", ru="Где место для омовения?"),
    dict(clip=(25.95, 27.83), speech=(26.25, 27.00), scene="exit",
         ar=["أَيْنَ", "الْمَخْرَجُ؟"], at=[26.25, 26.55], tr="Айна аль-махрадж?", ru="Где выход?"),
    dict(clip=(31.48, 33.55), speech=(31.78, 32.93), scene="lost",
         ar=["فَقَدْتُ", "مَجْمُوعَتِي"], at=[31.78, 32.15], tr="Факадту маджму‘ати", ru="Я потерял свою группу"),
    dict(clip=(40.40, 42.70), speech=(40.70, 41.67), scene="help",
         ar=["سَاعِدْنِي", "مِنْ", "فَضْلِكَ"], at=[40.70, 41.06, 41.18],
         tr="Са‘идни мин фадлик", ru="Помогите мне, пожалуйста"),
]
# closing call to action over the blurred last frame
CTA_DUR = 4.2
CTA_HEAD = "Хотите практиковать арабский через разговорную речь?"
CTA_LINE1, CTA_WORD, CTA_LINE2 = "Напишите слово", "арабский", "в комментариях"
TITLE_AR, TITLE_RU = "عِبَارَاتٌ لِلْعُمْرَةِ", "Часто используемые слова во время Умры"

# ---------------------------------------------------------------- framing & layout
FACE_X, FACE_Y = 575.0, 966.0        # speaker's face centre in the source (1080x1920 scale)
ZOOMS = [1.07, 1.10]                 # alternate per cut ("punch-in" jump cuts); face stays at x = 540
FACE_OUT_Y = FACE_X * 0 + 966.0 * 1.07 - 67   # face centre height in the output
SAFE_TOP, SAFE_BOTTOM, SAFE_L, SAFE_R, SAFE_R_LOW, SAFE_LOW_Y = 241, 1684, 45, 1029, 900, 1173
HEAD_BOX = (300, 665, 780, 1278)     # speaker's head in the output frame: no graphics here
TITLE_CY = 318                       # header 248..388
CARD_W, CARD_H, CARD_CY = 640, 236, 520   # scene card 402..638 (shadow clears the head)
PANEL_W, PANEL_H, PANEL_CY = 690, 376, 1478  # subtitle panel 1290..1666, x 195..885

def hdr_to_sdr():
    """iPhone clips are HDR (HLG / BT.2020): tone-map to SDR BT.709 so the colours look as in the original."""
    trc = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                          "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout.strip().strip(",")
    if trc in ("arib-std-b67", "smpte2084"):
        return ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
                "zscale=t=bt709:m=bt709:r=tv,format=gbrp,")
    return ""

def framing(z):
    sw, sh = 2 * round(W * z / 2), 2 * round(H * z / 2)
    cx = int(round(FACE_X * z - W / 2))
    cy = int(round(FACE_Y * z - FACE_OUT_Y))
    return f"scale={sw}:{sh},crop={W}:{H}:{min(max(cx, 0), sw - W)}:{min(max(cy, 0), sh - H)}"

# ---------------------------------------------------------------- fonts / drawing helpers
NAVY, GOLD, CREAM = (22, 33, 62), (247, 188, 62), (255, 250, 240)
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def ar_font(size):
    for n in ("tradbdo.ttf", "TraditionalArabic-Bold.ttf", "Amiri-Bold.ttf"):
        p = os.path.join(FONT_DIR, n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size, layout_engine=ImageFont.Layout.RAQM)

def mont(size, weight="Bold"):
    f = ImageFont.truetype(os.path.join(FONT_DIR, "Montserrat.ttf"), size)
    f.set_variation_by_name(weight)
    return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out_back(x, s=1.6):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1
def ease_out_cubic(x): return 1 - (1 - clamp(x)) ** 3
def ease_in_out(x): x = clamp(x); return x * x * (3 - 2 * x)

def text_sprite(text, font, fill, pad=8, glow=None, rtl=False):
    kw = dict(direction="rtl") if rtl else {}
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=font, **kw)
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), text, font=font, fill=fill, **kw)
    if glow:
        g = Image.new("RGBA", im.size, glow[:3] + (0,))
        g.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(glow[3])).point(lambda v: min(255, v * 2)))
        g.alpha_composite(im); im = g
    return im

def word_sprite(text, font, fill, pad=3):
    """Text sprite with a fixed height (font ascent + descent) so words share one baseline."""
    asc, desc = font.getmetrics()
    w_ = int(math.ceil(font.getlength(text)))
    im = Image.new("RGBA", (w_ + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad, pad), text, font=font, fill=fill, anchor="la")
    return im

_emoji_cache = {}
def emoji(ch, size):
    key = (ch, size)
    if key not in _emoji_cache:
        f = ImageFont.truetype(EMOJI_FONT, 109, layout_engine=ImageFont.Layout.RAQM)
        im = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((20, 20), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        s = size / max(im.size)
        _emoji_cache[key] = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    return _emoji_cache[key]

def rounded(size, r, fill, outline=None, width=0):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=fill, outline=outline, width=width)
    return im

def shadowed(im, radius=12, offset=(0, 6), alpha=110, pad=14):
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.getchannel("A").point(lambda v: v * alpha // 255))
    out.alpha_composite(sh, (pad + offset[0], pad + offset[1]))
    out = out.filter(ImageFilter.GaussianBlur(radius))
    out.alpha_composite(im, (pad, pad))
    return out

def put(base, sp, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.003 or scale <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        sp = sp.resize((max(1, round(sp.width * scale)), max(1, round(sp.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.1:
        sp = sp.rotate(rot, Image.BICUBIC, expand=True)
    if alpha < 0.999:
        sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = round(cx - sp.width / 2), round(cy - sp.height / 2)
    l, t = max(0, -x), max(0, -y)
    r, b = min(sp.width, base.width - x), min(sp.height, base.height - y)
    if r <= l or b <= t:
        return
    if (l, t, r, b) != (0, 0, sp.width, sp.height):
        sp = sp.crop((l, t, r, b))
    base.alpha_composite(sp, (x + l, y + t))

def wrap(text, font, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    if d.textlength(text, font=font) <= maxw:
        return [text]
    ws = text.split()
    k = min(range(1, len(ws)), key=lambda k: max(d.textlength(" ".join(ws[:k]), font=font),
                                                 d.textlength(" ".join(ws[k:]), font=font)))
    return [" ".join(ws[:k]), " ".join(ws[k:])]

# ---------------------------------------------------------------- static sprites
def build_header():
    pw, ph = 930, 140
    p = rounded((pw, ph), 36, NAVY + (228,), outline=GOLD + (255,), width=4)
    a = text_sprite(TITLE_AR, ar_font(58), GOLD + (255,), pad=4, rtl=True)
    p.alpha_composite(a, ((pw - a.width) // 2, 4 + (78 - a.height) // 2))
    r = text_sprite(TITLE_RU, mont(29, "Bold"), (255, 255, 255, 255), pad=3)
    p.alpha_composite(r, ((pw - r.width) // 2, 97))
    return shadowed(p)

def build_card():
    return shadowed(rounded((CARD_W, CARD_H), 36, CREAM + (238,), outline=GOLD + (255,), width=5))

def build_panel():
    return shadowed(rounded((PANEL_W, PANEL_H), 44, NAVY + (232,), outline=GOLD + (255,), width=5))

def build_badge(i, n):
    b = rounded((132, 46), 23, GOLD + (255,))
    t = text_sprite(f"{i} / {n}", mont(28, "ExtraBold"), NAVY + (255,), pad=2)
    b.alpha_composite(t, ((132 - t.width) // 2, (46 - t.height) // 2))
    return shadowed(b, radius=6, offset=(0, 3), pad=8)

def build_cta_head():
    f = mont(50, "ExtraBold")
    lines = wrap(CTA_HEAD, f, 800)
    while max(f.getlength(l) for l in lines) > 830:
        f = mont(f.size - 2, "ExtraBold"); lines = wrap(CTA_HEAD, f, 800)
    sps = [text_sprite(l, f, (255, 255, 255, 255), pad=4) for l in lines]
    pw = 930; ph = 70 + sum(s.height for s in sps) + 8 * (len(sps) - 1)
    p = rounded((pw, ph), 40, NAVY + (235,), outline=GOLD + (255,), width=5)
    y = 35
    for sp in sps:
        p.alpha_composite(sp, ((pw - sp.width) // 2, y)); y += sp.height + 8
    return shadowed(p)

def build_cta_pill():
    e = emoji("💬", 64)
    t = text_sprite(f"«{CTA_WORD}»", mont(62, "ExtraBold"), NAVY + (255,), pad=4)
    pw, ph = e.width + t.width + 110, 120
    p = rounded((pw, ph), 60, GOLD + (255,))
    p.alpha_composite(e, (44, (ph - e.height) // 2))
    p.alpha_composite(t, (44 + e.width + 20, (ph - t.height) // 2))
    return shadowed(p, radius=10, offset=(0, 6), pad=14)

def cta_line2():
    t = text_sprite(CTA_LINE2, mont(50, "Bold"), (255, 255, 255, 255), pad=4)
    e = emoji("👇", 56)
    im = Image.new("RGBA", (t.width + e.width + 14, max(t.height, e.height)), (0, 0, 0, 0))
    im.alpha_composite(t, (0, (im.height - t.height) // 2))
    im.alpha_composite(e, (t.width + 14, (im.height - e.height) // 2))
    return im

AR_SIZE = 78
def arabic_words(words):
    """Sprites for each word in two states (dim / lit) and their x centres, laid out right-to-left."""
    f = ar_font(AR_SIZE)
    dim = [text_sprite(w, f, (255, 255, 255, 120), pad=18, rtl=True) for w in words]
    lit = [text_sprite(w, f, GOLD + (255,), pad=18, rtl=True) for w in words]   # plain yellow, no glow
    gap = 22 - 36  # sprites carry 18 px padding on each side
    total = sum(s.width for s in dim) + gap * (len(dim) - 1)
    scale = min(1.0, (PANEL_W - 50) / total)
    xs, x = [], W / 2 + total * scale / 2
    for s in dim:
        w_ = s.width * scale
        xs.append(x - w_ / 2); x -= w_ + gap * scale
    return dim, lit, xs, scale

# ---------------------------------------------------------------- themed scenes (drawn inside the card)
def scene(name, lt, layer, cx, cy):
    """Draw an animated emoji scene centred at (cx, cy); lt = seconds since the clip started."""
    L, T = cx - CARD_W / 2, cy - CARD_H / 2
    def P(e, size, x, y, delay=0.0, alpha=1.0, rot=0.0, scale=1.0):
        k = ease_out_back((lt - delay) / 0.4, 2.0)
        if k > 0.01:
            put(layer, emoji(e, size), L + x, T + y, scale=k * scale, alpha=alpha * clamp((lt - delay) / 0.1), rot=rot)
    bob = math.sin(lt * 9) * 4
    if name == "intro":
        P("🕋", 150, CARD_W / 2, CARD_H / 2 + 6)
        for k, (x, y, s) in enumerate([(170, 60, 46), (470, 70, 40), (150, 190, 34), (500, 185, 44), (240, 120, 28)]):
            tw = 0.6 + 0.4 * math.sin(lt * 5 + k * 1.7)
            P("✨", s, x, y, delay=0.25 + 0.12 * k, scale=tw)
    elif name == "entrance":
        P("🕌", 150, 470, 125)
        walk = ease_in_out((lt - 0.3) / 1.8)
        P("🚶", 96, 90 + 240 * walk, 150 + bob * (walk < 1), delay=0.2)
        P("➡️", 46, 300 + 30 * math.sin(lt * 6), 60, delay=0.5, alpha=0.9)
    elif name in ("safa", "marwa"):
        lab = ar_font(36)
        for k, (x, nm) in enumerate([(150, "الصَّفَا"), (490, "الْمَرْوَةُ")]):
            active = (k == 0) == (name == "safa")
            pulse = 1 + (0.06 * math.sin(lt * 6) if active and lt > 0.6 else 0)
            P("⛰️", 122, x, 112, delay=0.05 * k, scale=pulse, alpha=1.0 if active else 0.55)
            t_ = text_sprite(nm, lab, (NAVY if active else (120, 120, 140)) + (255,), pad=4, rtl=True)
            put(layer, t_, L + x, T + 212, alpha=clamp((lt - 0.2) / 0.2))
            if active:
                drop = ease_out_back((lt - 0.45) / 0.45, 2.2)
                put(layer, emoji("📍", 52), L + x, T + 40 - 30 * (1 - drop), alpha=clamp((lt - 0.45) / 0.1))
        if name == "safa":
            P("🚶", 70, 255, 160 + bob, delay=0.3)
        else:
            walk = ease_in_out((lt - 0.2) / 1.4)
            P("🚶", 70, 255 + 130 * walk, 160 + bob * (walk < 1), delay=0.1)
    elif name == "wudu":
        P("🚰", 110, CARD_W / 2, 70)
        P("🤲", 110, CARD_W / 2, 185, delay=0.15)
        if lt > 0.5:
            for k in range(3):
                ph = ((lt - 0.5) * 1.6 + k / 3) % 1.0
                put(layer, emoji("💧", 34), L + CARD_W / 2 + (k - 1) * 18, T + 115 + 60 * ph * ph,
                    alpha=clamp(1 - ph) * clamp((lt - 0.5) / 0.2))
        P("✨", 34, CARD_W / 2 + 120, 150, delay=0.9, scale=0.7 + 0.3 * math.sin(lt * 6))
    elif name == "exit":
        P("🚪", 150, 470, 125)
        run = ease_in_out((lt - 0.3) / 1.4)
        P("🏃", 96, 100 + 250 * run, 150 + bob * (run < 1), delay=0.2)
        for k in range(2):
            ph = ((lt - 0.5) * 1.2 + k / 2) % 1.0
            put(layer, emoji("➡️", 44), L + 250 + 120 * ph, T + 55, alpha=clamp(lt - 0.5) * math.sin(math.pi * ph))
    elif name == "lost":
        drift = ease_in_out((lt - 0.6) / 1.2)
        P("👥", 120, 430 + 90 * drift, 130, alpha=1 - 0.6 * drift)
        P("🧍", 120, 170, 140, delay=0.15)
        P("❓", 56, 235, 60 + 6 * math.sin(lt * 5), delay=0.5, rot=10 * math.sin(lt * 4))
        P("😟", 46, 110, 60, delay=0.7)
    elif name == "help":
        P("🙏", 120, 170, 130)
        P("🤝", 130, 470, 130, delay=0.7)
        hb = 1 + 0.15 * max(0, math.sin(lt * 7))
        P("❤️", 50, 320, 120, delay=0.45, scale=hb)

# ---------------------------------------------------------------- SFX (synthesised, quiet, ducked)
def env_exp(n, tau): return np.exp(-np.arange(n) / (tau * SR))
def sfx_pop():
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = 950 * np.exp(-t * 18) + 260
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.035) * 0.55
def sfx_whoosh(dur=0.45):
    n = int(dur * SR); noise = np.random.default_rng(3).normal(0, 1, n)
    out = np.zeros(n); y = 0.0; cut = np.linspace(0.02, 0.35, n)
    for i in range(n):
        y += cut[i] * (noise[i] - y); out[i] = y
    return out / np.abs(out).max() * np.sin(np.pi * np.linspace(0, 1, n)) ** 2 * 0.30
def sfx_chime():
    n = int(1.2 * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k, f in enumerate([1318.5, 1568, 2093]):
        st = int(0.06 * k * SR); m = n - st
        s[st:] += np.sin(2 * np.pi * f * t[:m]) * np.exp(-t[:m] / 0.35)
    s *= np.minimum(1, t / 0.004)
    return s / np.abs(s).max() * 0.40
def sfx_tick():
    n = int(0.06 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2400 * t) * env_exp(n, 0.008) * 0.25
SFX = dict(pop=sfx_pop(), whoosh=sfx_whoosh(), chime=sfx_chime(), tick=sfx_tick())
SFX_LEVEL = 0.20

# ---------------------------------------------------------------- audio
VOICE_CHAIN = ("highpass=f=75,afftdn=nf=-30:tn=1,equalizer=f=250:t=q:w=1.2:g=-2.5,"
               "equalizer=f=3200:t=q:w=1.4:g=4,equalizer=f=8000:t=q:w=1:g=1.5,"
               "acompressor=threshold=-26dB:ratio=3.5:attack=6:release=150:makeup=8dB")
def voice_wav():
    out = os.path.join(TMP, "voice.wav")
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", SRC, "-vn", "-af",
                           VOICE_CHAIN + ",loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]*\}", meas)[-1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-vn", "-af", VOICE_CHAIN + "," + ln,
                    "-ac", "2", "-ar", str(SR), out], check=True)
    return out

def load_audio(path, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a}", "-to", f"{b}", "-i", path, "-ac", "2", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768

# ---------------------------------------------------------------- main
def main():
    global HDR_VF
    HDR_VF = hdr_to_sdr()
    segs = [dict(INTRO, kind="intro", scene="intro")] + [dict(p, kind="phrase") for p in PHRASES]
    off = 0.0
    for k, s in enumerate(segs):
        a, b = s["clip"]
        s["o0"], s["len"], s["zoom"] = off, b - a, ZOOMS[k % 2]
        s["o"] = (lambda a, o: (lambda t: o + t - a))(a, off)
        off += b - a
    quiz_total = off
    total = off + CTA_DUR
    nfr = int(round(total * FPS))

    # audio: cut clips, 12 ms fades at every join
    vw = voice_wav()
    chunks = []
    for s in segs:
        ch = load_audio(vw, *s["clip"])[:int(round(s["len"] * SR))]
        ch = np.concatenate([ch, np.zeros((max(0, int(round(s["len"] * SR)) - len(ch)), 2), np.float32)])
        nf = int(0.012 * SR); ch[:nf] *= np.linspace(0, 1, nf)[:, None]; ch[-nf:] *= np.linspace(1, 0, nf)[:, None]
        chunks.append(ch)
    audio = np.concatenate(chunks)
    audio = np.concatenate([audio, np.zeros((max(0, int(total * SR) - len(audio)), 2), np.float32)])[:int(total * SR)]
    bus = np.zeros(len(audio), np.float32)
    def add(name, t, g=1.0):
        x = SFX[name] * g * SFX_LEVEL; i = int(max(0, t) * SR)
        if i < len(bus):
            m = min(len(x), len(bus) - i); bus[i:i + m] += x[:m]
    add("chime", 0.05, 0.8)
    for s in segs[1:]:
        add("whoosh", s["o0"] - 0.18, 0.8)
        add("pop", s["o0"] + 0.02, 0.9)
        for t in s["at"]:
            add("tick", s["o"](t) - 0.03, 0.8)
    add("whoosh", quiz_total - 0.15, 1.0)
    add("pop", quiz_total + 0.35, 1.0)
    add("pop", quiz_total + 0.75, 0.8)
    add("chime", quiz_total + 1.05, 0.9)
    hop = SR // 100; mono = np.abs(audio.mean(1)); nh = len(mono) // hop
    rms = np.sqrt((mono[:nh * hop].reshape(nh, hop) ** 2).mean(1)); act = (rms > 0.03).astype(np.float32)
    g = np.empty(nh, np.float32); cur = 0.0
    for i, a_ in enumerate(act):
        cur += (a_ - cur) * (0.6 if a_ > cur else 0.06); g[i] = 1 - 0.75 * cur
    gain = np.repeat(g, hop); gain = np.concatenate([gain, np.full(len(bus) - len(gain), gain[-1], np.float32)])
    audio += (bus * gain)[:, None]
    audio *= min(1.0, 0.89 / np.abs(audio).max())
    wav_path = os.path.join(TMP, "mix.wav")
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())

    # optional colour grade matching the earlier videos
    lut = None
    if GRADE_REF:
        lut = os.path.join(TMP, "grade.cube")
        subprocess.run([sys.executable, os.path.join(HERE, "tools", "make_lut.py"), GRADE_REF, SRC, lut],
                       check=True, capture_output=True)

    # sprites
    header, card, panel = build_header(), build_card(), build_panel()
    n_ph = len(PHRASES)
    for k, s in enumerate(segs):
        if s["kind"] == "phrase":
            s["badge"] = build_badge(k, n_ph)
            s["dim"], s["lit"], s["xs"], s["sc"] = arabic_words(s["ar"])
            s["tr_sp"] = text_sprite(s["tr"], mont(30, "SemiBold"), GOLD + (235,), pad=3)
            fr = mont(40, "Bold")
            s["ru_sp"] = [text_sprite(l, fr, (255, 255, 255, 255), pad=3) for l in wrap(s["ru"], fr, PANEL_W - 70)]
        else:
            fr = mont(44, "ExtraBold")
            s["ru_sp"] = [(word_sprite(w, fr, (255, 255, 255, 255)), t) for w, t in s["ru_words"]]
            s["ar_sp"] = text_sprite(s["ar"], ar_font(50), GOLD + (255,), pad=6, rtl=True)

    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", wav_path, "-c:v", "libx264", "-preset", "medium",
                            "-crf", "19", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p",
                            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    audit = dict(frames=0, outside=0, head=0)
    def check(ov, t, head=True):
        a = ov.getchannel("A").point(lambda v: 255 if v > 24 else 0)
        audit["frames"] += 1
        bb = a.getbbox()
        if not bb: return
        if (bb[0] < SAFE_L or bb[1] < SAFE_TOP or bb[2] > SAFE_R or bb[3] > SAFE_BOTTOM
                or a.crop((SAFE_R_LOW, SAFE_LOW_Y, W, H)).getbbox()):
            audit["outside"] += 1; audit["last_outside"] = (round(t, 2), bb)
        if head and a.crop(HEAD_BOX).getbbox():
            audit["head"] += 1; audit["last_head"] = (round(t, 2), a.crop(HEAD_BOX).getbbox())

    fsz = W * H * 3
    f_out = 0
    first_phrase_o = segs[1]["o0"]
    for k, s in enumerate(segs):
        a, b = s["clip"]
        vf = HDR_VF + f"fps={FPS}," + framing(s["zoom"]) + (f",lut3d={lut}" if lut else "")
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a}", "-to", f"{b + 0.2}", "-i", SRC, "-an",
                                "-vf", vf, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
        frame = None
        end_f = int(round((s["o0"] + s["len"]) * FPS))
        while f_out < end_f:
            buf = dec.stdout.read(fsz)
            if len(buf) == fsz: frame = buf
            t = f_out / FPS
            lt = t - s["o0"]                 # time within this clip
            src_t = a + lt                    # matching source time
            base = Image.frombuffer("RGB", (W, H), frame).convert("RGBA")
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pop = ease_out_back(lt / 0.3, 1.3)  # quick refresh of the cards at every cut

            # header: appears as the intro ends, stays for the list
            if t >= first_phrase_o - 0.35:
                ht = t - (first_phrase_o - 0.35)
                put(ov, header, W / 2, TITLE_CY, scale=0.88 + 0.12 * ease_out_back(ht / 0.4, 1.3), alpha=clamp(ht / 0.2))
            # scene card
            put(ov, card, W / 2, CARD_CY, scale=0.9 + 0.1 * pop, alpha=clamp(lt / 0.12))
            scene(s["scene"], lt, ov, W / 2, CARD_CY)
            # subtitle panel
            put(ov, panel, W / 2, PANEL_CY, scale=0.94 + 0.06 * pop, alpha=clamp(lt / 0.12))
            top = PANEL_CY - PANEL_H / 2
            if s["kind"] == "intro":
                # Russian words appear as they are spoken, on two lines
                d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
                words = s["ru_sp"]
                line1, line2 = words[:2], words[2:]
                for li, line in enumerate((line1, line2)):
                    widths = [w.width - 6 for w, _ in line]
                    tot = sum(widths) + 14 * (len(line) - 1)
                    x = W / 2 - tot / 2
                    for (sp, wt), w_ in zip(line, widths):
                        k_ = clamp((src_t - wt + 0.05) / 0.22)
                        if k_ > 0:
                            put(ov, sp, x + w_ / 2, top + 110 + li * 70 + 14 * (1 - ease_out_cubic(k_)),
                                alpha=k_, scale=0.9 + 0.1 * ease_out_back(k_, 2))
                        x += w_ + 14
                ak = clamp((src_t - s["speech"][1] + 0.2) / 0.35)
                put(ov, s["ar_sp"], W / 2, top + 290, alpha=ak, scale=0.92 + 0.08 * ease_out_cubic(ak))
            else:
                put(ov, s["badge"], W / 2, top + 38, scale=pop)
                for i, (dim, lit, x) in enumerate(zip(s["dim"], s["lit"], s["xs"])):
                    on = clamp((src_t - s["at"][i]) / 0.15)
                    yb = top + 132
                    put(ov, dim, x, yb, scale=s["sc"], alpha=1 - on)
                    if on > 0:
                        put(ov, lit, x, yb, scale=s["sc"], alpha=on)
                rk = clamp((src_t - s["speech"][0] - 0.15) / 0.3)
                put(ov, s["tr_sp"], W / 2, top + 222, alpha=rk)
                for li, sp in enumerate(s["ru_sp"]):
                    yy = top + (292 if len(s["ru_sp"]) == 1 else 272 + li * 46)
                    put(ov, sp, W / 2, yy + 10 * (1 - ease_out_cubic(rk)), alpha=rk)
            check(ov, t)
            base.alpha_composite(ov)
            enc.stdin.write(base.convert("RGB").tobytes())
            f_out += 1
        dec.kill()
        last_raw, last_ov = frame, ov
        print(f"clip {k + 1}/{len(segs)} done", flush=True)

    # ---- CTA: last frame blurs out, the card pops in
    head_sp = build_cta_head()
    l1 = text_sprite(CTA_LINE1, mont(50, "Bold"), (255, 255, 255, 255), pad=4)
    l2 = cta_line2()
    pill = build_cta_pill()
    last_img = Image.frombuffer("RGB", (W, H), last_raw)
    blur_cache = {}
    while f_out < nfr:
        t = f_out / FPS; ct = t - quiz_total
        r = round(30 * ease_out_cubic(ct / 0.5))
        if r not in blur_cache:
            blur_cache[r] = last_img.filter(ImageFilter.GaussianBlur(r)) if r else last_img
        base = blur_cache[r].convert("RGBA")
        base.alpha_composite(Image.new("RGBA", (W, H), NAVY + (int(120 * ease_out_cubic(ct / 0.5)),)))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if ct < 0.3:
            fo = last_ov.copy(); fo.putalpha(fo.getchannel("A").point(lambda v: int(v * (1 - ct / 0.3))))
            ov.alpha_composite(fo)
        k1 = (ct - 0.3) / 0.45
        put(ov, head_sp, W / 2, 700, scale=0.7 + 0.3 * ease_out_back(k1, 0.8), alpha=clamp(k1 / 0.4))
        k2 = (ct - 0.7) / 0.35
        put(ov, l1, W / 2, 925 + 20 * (1 - ease_out_cubic(k2)), alpha=clamp(k2))
        k3 = (ct - 1.0) / 0.45
        pulse = 1 + 0.045 * math.sin(max(0, ct - 1.5) * 6.5)
        put(ov, pill, W / 2, 1055, scale=ease_out_back(k3, 2.2) * pulse, alpha=clamp(k3 / 0.3))
        k4 = (ct - 1.3) / 0.35
        put(ov, l2, W / 2, 1175 + 20 * (1 - ease_out_cubic(k4)) + 6 * math.sin(max(0, ct - 1.7) * 5), alpha=clamp(k4))
        check(ov, t, head=False)
        base.alpha_composite(ov)
        enc.stdin.write(base.convert("RGB").tobytes())
        f_out += 1
    print("cta done", flush=True)
    enc.stdin.close(); enc.wait()
    print("done", OUT, f"{total:.2f}s", "| safe-zone audit:", audit)

if __name__ == "__main__":
    main()
