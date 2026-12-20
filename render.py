#!/usr/bin/env python3
"""Render 4 "guess the prophet by emoji" quiz videos from the source talking-head clip.

Usage: python3 render.py SOURCE.MOV OUT_DIR FONT_DIR [--cta-ru RU.MOV] [--cta-kk KK.MOV] [video_index ...]
FONT_DIR must hold Montserrat.ttf (variable) and the Arabic fonts (see ARABIC_FONT*).
"""
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

_args = sys.argv[1:]
CTA_SRC = {}
for _k in ("ru", "kk"):
    if f"--cta-{_k}" in _args:
        _i = _args.index(f"--cta-{_k}"); CTA_SRC[_k] = _args[_i + 1]; del _args[_i:_i + 2]
SRC, OUT_DIR, FONT_DIR = _args[0], _args[1], _args[2]
ONLY = [int(a) for a in _args[3:]]
W, H, FPS, SR = 1080, 1920, 30, 48000

# Traditional Arabic is used if present in FONT_DIR, otherwise Amiri (closest free naskh face).
def arabic_font_path(bold):
    for n in (["tradbdo.ttf", "TraditionalArabic-Bold.ttf"] if bold else ["trado.ttf", "TraditionalArabic.ttf"]):
        p = os.path.join(FONT_DIR, n)
        if os.path.exists(p):
            return p
    return os.path.join(FONT_DIR, "Amiri-Bold.ttf" if bold else "Amiri-Regular.ttf")

EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def ar(size, bold=True):
    return ImageFont.truetype(arabic_font_path(bold), size, layout_engine=ImageFont.Layout.RAQM)

def mont(size, weight="Bold"):
    f = ImageFont.truetype(os.path.join(FONT_DIR, "Montserrat.ttf"), size)
    f.set_variation_by_name(weight)
    return f

# ---------------------------------------------------------------- data
# times are in source-video seconds (from word-level transcription + energy onsets)
P = [
    dict(ans="يُونُسُ عَلَيْهِ السَّلَامُ", ru="Пророк Юнус", L=6.60, name=10.45, xend=9.85,
         words=[("🐋", "حُوتٌ", "кит", 2.75), ("🌊", "بَحْرٌ", "море", 3.98), ("🤲🏻", "دُعَاءٌ", "дуа", 4.90)]),
    dict(ans="نُوحٌ عَلَيْهِ السَّلَامُ", ru="Пророк Нух", L=16.65, name=20.18, xend=19.70,
         words=[("🚢", "سَفِينَةٌ", "корабль", 12.20), ("🌧️", "مَطَرٌ", "дождь", 13.73), ("🌊", "طُوفَانٌ", "потоп", 14.93)]),
    dict(ans="مُوسَى عَلَيْهِ السَّلَامُ", ru="Пророк Муса", L=24.30, name=27.58, xend=26.88,
         words=[("🪄", "عَصًا", "посох", 21.30), ("🐍", "ثُعْبَانٌ", "змея", 22.43), ("🌊", "بَحْرٌ", "море", 23.43)]),
    dict(ans="إِبْرَاهِيمُ عَلَيْهِ السَّلَامُ", ru="Пророк Ибрахим", L=32.58, name=35.25, xend=35.05,
         words=[("🔥", "نَارٌ", "огонь", 29.10), ("🕋", "كَعْبَةٌ", "Кааба", 30.35), ("⭐", "نَجْمٌ", "звезда", 31.38)]),
    dict(ans="يُوسُفُ عَلَيْهِ السَّلَامُ", ru="Пророк Юсуф", L=41.05, name=44.60, xend=44.12,
         words=[("🌙", "قَمَرٌ", "луна", 36.55), ("☀️", "شَمْسٌ", "солнце", 37.77), ("⭐", "نَجْمٌ", "звезда", 39.03),
                ("👕", "قَمِيصٌ", "рубашка", 39.95)]),
    dict(ans="سُلَيْمَانُ عَلَيْهِ السَّلَامُ", ru="Пророк Сулейман", L=49.98, name=52.65, xend=52.12,
         words=[("🐜", "نَمْلَةٌ", "муравей", 46.28), ("🐦", "طَائِرٌ", "птица", 47.48), ("👑", "مُلْكٌ", "царская власть", 48.45)]),
    dict(ans="صَالِحٌ عَلَيْهِ السَّلَامُ", ru="Пророк Салих", L=57.70, name=60.10, xend=59.70,
         words=[("🐪", "نَاقَةٌ", "верблюдица", 54.40), ("🪨", "صَخْرَةٌ", "скала", 55.55), ("💧", "مَاءٌ", "вода", 56.48)]),
    dict(ans="أَيُّوبُ عَلَيْهِ السَّلَامُ", ru="Пророк Айюб", L=64.08, name=66.70, xend=66.42,
         words=[("🤒", "مَرَضٌ", "болезнь", 61.38), ("🤲🏻", "دُعَاءٌ", "дуа", 62.23), ("💧", "مَاءٌ", "вода", 63.00)]),
    dict(ans="عِيسَى عَلَيْهِ السَّلَامُ", ru="Пророк Иса", L=71.53, name=74.40, xend=74.17,
         words=[("👶🏻", "طِفْلٌ", "ребёнок", 68.58), ("🌴", "نَخْلَةٌ", "пальма", 69.65), ("🗣️", "كَلَامٌ", "речь", 70.58)]),
    dict(ans="دَاوُدُ عَلَيْهِ السَّلَامُ", ru="Пророк Дауд", L=79.23, name=82.93, xend=82.53,
         words=[("🐦", "طَيْرٌ", "птицы", 76.05), ("⛰️", "جَبَلٌ", "гора", 77.10), ("🪨", "حَجَرٌ", "камень", 78.28)]),
    dict(ans="شُعَيْبٌ عَلَيْهِ السَّلَامُ", ru="Пророк Шуайб", L=87.95, name=90.88, xend=90.58,
         words=[("⚖️", "مِيزَانٌ", "весы", 84.60), ("🛒", "تِجَارَةٌ", "торговля", 85.85), ("💰", "مَالٌ", "деньги", 86.73)]),
    dict(ans="مُحَمَّدٌ ﷺ", ru="Пророк Мухаммад", L=95.68, name=97.78, xend=97.43,
         words=[("🕋", "كَعْبَةٌ", "Кааба", 92.08), ("📖", "الصَّلَاةُ", "намаз", 93.03), ("🌙", "قَمَرٌ", "луна", 94.38)]),
]
# end of the spoken "الإجابة" cue, and onset of "نعم صحيح" (yes, correct) -- the timer ends there
LEND = [7.10, 17.00, 24.68, 32.95, 41.50, 50.33, 58.05, 64.45, 71.90, 79.60, 88.40, 96.00]
YES = [8.90, 18.90, 25.35, 34.20, 43.10, 51.25, 59.00, 65.53, 73.30, 81.12, 89.68, 96.96]
for _p, _l, _y in zip(P, LEND, YES):
    _p["lend"], _p["yes"] = _l, _y
# (start, end, prophets, caption language)
# each quiz part ends 0.15 s after the last "...عليه السلام"
VIDEOS = [(0.00, 28.60, P[0:3], "ru"), (28.75, 53.80, P[3:6], "ru"), (54.15, 75.57, P[6:9], "kk"),
          (75.75, 99.75, P[9:12], "kk")]
END_HOLD = 0.2
# spoken intro "خَمِّنِ النَّبِيَّ مِنَ الرُّمُوزِ" (source 0.35-2.08 s), prepended to videos that don't start with it
INTRO = (0.20, 2.22)
INTRO_FOR = {2, 3}
INTRO_XFADE = 0.25
LANG = "ru"
UI = {
    "ru": dict(title="Угадай пророка по эмодзи!", answer="Ответ"),
    "kk": dict(title="Пайғамбарды эмодзи арқылы тап!", answer="Жауап"),
}
KK = {  # Russian caption -> Kazakh caption
    "верблюдица": "інген", "скала": "жартас", "вода": "су", "болезнь": "ауру", "дуа": "дұға",
    "ребёнок": "сәби", "пальма": "құрма ағашы", "речь": "сөз", "птицы": "құстар", "гора": "тау",
    "камень": "тас", "весы": "таразы", "торговля": "сауда", "деньги": "ақша", "Кааба": "Қағба",
    "намаз": "намаз", "луна": "ай",
    "Пророк Салих": "Салих пайғамбар", "Пророк Айюб": "Әйюб пайғамбар", "Пророк Иса": "Иса пайғамбар",
    "Пророк Дауд": "Дәуіт пайғамбар", "Пророк Шуайб": "Шұғайып пайғамбар", "Пророк Мухаммад": "Мұхаммед пайғамбар",
}
def tr(text): return KK[text] if LANG == "kk" else text

# Call-to-action clips appended at the end: trim (s), keyword moment (s, in the original clip), captions
CTA = {
    # ru: "Хотите обучиться" (1.45-2.85) + "свободному владению ... «арабский»" (4.95-8.6); a second voice
    # says "угу" at 9.33, so the clip ends at 8.75. frame = (zoom, x offset) puts the face on the centre line
    "ru": dict(parts=[(1.45, 2.95), (4.95, 8.75)], lead=0.25, write_at=6.94, frame=(1.025, 1),
               head="Хотите свободно говорить на арабском?",
               line="Напишите в комментариях", word="арабский"),
    # kk: the first take (1.8-6.5 s) is a false start; the clean take starts at 7.4 s
    "kk": dict(parts=[(7.30, 12.18)], lead=0.15, write_at=9.44, frame=(1.0, 0), head="Араб тілінде еркін сөйлегің келе ме?",
               line="Комментарийге жазыңыз", word="араб тілі"),
}
# per-video CTA overrides (video index -> fields)
CTA_OVERRIDE = {
    0: dict(parts=[(1.45, 2.25), (4.95, 8.75)]),   # video 1: drop the drawn-out pause after "обучиться"
}
CTA_TAIL = 0.0
CTA_XFADE = 0.9
PART_XFADE = 0.2   # dissolve over the jump cut between CTA parts
# quiz footage: zoom 4.5 % and shift so the speaker's face sits on x = 540 (it is at x = 563 in the source)
QUIZ_VF = f"fps=30,scale=1129:2006,crop=1080:1920:48:46"
TIMER = 3.0
AR_DIGITS = "٠١٢٣٤٥٦٧٨٩"

# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out_back(x, s=1.9):
    x = clamp(x); x -= 1
    return x * x * ((s + 1) * x + s) + 1
def ease_out_cubic(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_cubic(x): x = clamp(x); return x ** 3

# ---------------------------------------------------------------- sprites
NAVY = (22, 33, 62)
GOLD = (247, 188, 62)
CREAM = (255, 250, 240)

def text_sprite(text, font, fill, pad=20, glow=None, stroke=0, stroke_fill=None, direction=None):
    kw = dict(direction=direction) if direction else {}
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke, **kw)
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - t), text, font=font, fill=fill, stroke_width=stroke,
                            stroke_fill=stroke_fill, **kw)
    if glow:
        g = Image.new("RGBA", im.size, glow[:3] + (0,))
        g.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(glow[3])).point(lambda v: min(255, v * 2)))
        g.alpha_composite(im)
        im = g
    return im

def emoji_sprite(ch, size):
    f = ImageFont.truetype(EMOJI_FONT, 109, layout_engine=ImageFont.Layout.RAQM)
    im = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 20), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    s = size / max(im.size)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)

def shadowed(im, radius=18, offset=(0, 10), alpha=110, pad=40):
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.putalpha(im.getchannel("A").point(lambda v: v * alpha // 255))
    out.alpha_composite(sh, (pad + offset[0], pad + offset[1]))
    out = out.filter(ImageFilter.GaussianBlur(radius))
    out.alpha_composite(im, (pad, pad))
    return out

def rounded(size, r, fill, outline=None, width=0):
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=fill, outline=outline, width=width)
    return im

def wrap_ru(text, font, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    if d.textlength(text, font=font) <= maxw:
        return [text]
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    lines.append(cur)
    return lines

# ---------------------------------------------------------------- layout
# Instagram Reels safe zone (1080x1920): keep everything inside y 241..1684, x 45..1029,
# and left of x 900 below y 1173 (UI buttons). The speaker's head (hair..beard) spans
# about y 780..1290, x 380..750 in the source, so nothing is drawn there.
SAFE_TOP, SAFE_BOTTOM, SAFE_L, SAFE_R, SAFE_R_LOW = 241, 1684, 45, 1029, 900
HEAD_TOP, HEAD_BOTTOM = 775, 1295
HEAD_BOX = (350, 790, 735, 1290)   # speaker's head after centring (x0, y0, x1, y1), kept free of graphics
TITLE_CY = 322            # title panel 236..400 incl. shadow; panel itself 248..388
CARD_H, CARD_CY = 300, 610  # cards 460..760
PANEL_W, PANEL_H = 690, 372
PANEL_CX, PANEL_CY = W // 2, 1298 + PANEL_H // 2   # centred: x 195..885, y 1298..1670 (shadow stays inside the safe zone)

def card_sprite(emoji, arw, ruw, cw):
    ch = CARD_H
    card = rounded((cw, ch), 34, CREAM + (240,), outline=GOLD + (255,), width=5)
    e = emoji_sprite(emoji, 112 if cw > 260 else 100)
    card.alpha_composite(e, ((cw - e.width) // 2, 22 + (112 - e.height) // 2))
    fa = ar(56 if cw > 260 else 50)
    a = text_sprite(arw, fa, NAVY + (255,), pad=8, direction="rtl")
    if a.width > cw - 16:
        a = a.resize((cw - 16, round(a.height * (cw - 16) / a.width)), Image.LANCZOS)
    card.alpha_composite(a, ((cw - a.width) // 2, 140 + (90 - a.height) // 2))
    fr = mont(28 if cw > 260 else 25, "SemiBold")
    lines = wrap_ru(ruw, fr, cw - 26)
    y = 238 if len(lines) == 1 else 224
    for ln in lines:
        s_ = text_sprite(ln, fr, (190, 70, 60, 255), pad=4)
        card.alpha_composite(s_, ((cw - s_.width) // 2, y))
        y += 32
    return shadowed(card, radius=14, offset=(0, 8), pad=24)

def build_title():
    pw, ph = 930, 150
    panel = rounded((pw, ph), 38, NAVY + (225,), outline=GOLD + (255,), width=4)
    t1 = text_sprite("خَمِّنِ النَّبِيَّ مِنَ الرُّمُوزِ!", ar(60), GOLD + (255,), pad=4, direction="rtl")
    panel.alpha_composite(t1, ((pw - t1.width) // 2, 12 + (88 - t1.height) // 2))
    t2 = text_sprite(UI[LANG]["title"], mont(32, "Bold"), (255, 255, 255, 255), pad=4)
    panel.alpha_composite(t2, ((pw - t2.width) // 2, 100))
    return shadowed(panel, radius=12, offset=(0, 6), pad=14)

def build_badge(i, n):
    b = rounded((150, 50), 25, GOLD + (255,))
    t = text_sprite(f"{i} / {n}", mont(30, "ExtraBold"), NAVY + (255,), pad=3)
    b.alpha_composite(t, ((150 - t.width) // 2, (50 - t.height) // 2))
    return shadowed(b, radius=8, offset=(0, 4), pad=12)

def build_answer_panel():
    p = rounded((PANEL_W, PANEL_H), 44, NAVY + (232,), outline=GOLD + (255,), width=5)
    t = text_sprite("الإِجَابَةُ", ar(66), GOLD + (255,), pad=4, direction="rtl")
    r = text_sprite(UI[LANG]["answer"], mont(28, "SemiBold"), (255, 255, 255, 210), pad=4)
    gap = 22
    x0 = (PANEL_W - (t.width + gap + r.width)) // 2
    p.alpha_composite(r, (x0, 22 + (88 - r.height) // 2 + 6))
    p.alpha_composite(t, (x0 + r.width + gap, 10 + (88 - t.height) // 2))
    ImageDraw.Draw(p).line((60, 104, PANEL_W - 60, 104), fill=GOLD + (110,), width=2)
    return shadowed(p, radius=14, offset=(0, 8), pad=12)

CONTENT_CY = PANEL_CY - PANEL_H // 2 + 104 + (PANEL_H - 104) // 2   # centre of area under the header

def build_answer(pr):
    maxw = PANEL_W - 60
    a = text_sprite(pr["ans"], ar(84), (255, 255, 255, 255), pad=22, glow=GOLD + (12,), direction="rtl")
    if a.width > maxw:
        a = a.resize((maxw, round(a.height * maxw / a.width)), Image.LANCZOS)
    r = text_sprite(tr(pr["ru"]), mont(38, "Bold"), GOLD + (255,), pad=6)
    im = Image.new("RGBA", (max(a.width, r.width), a.height + r.height - 18), (0, 0, 0, 0))
    im.alpha_composite(a, ((im.width - a.width) // 2, 0))
    im.alpha_composite(r, ((im.width - r.width) // 2, a.height - 18))
    return im

def build_cta_head(text):
    pw = 930
    f = mont(46, "ExtraBold")
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    words = text.split()
    if d.textlength(text, font=f) <= pw - 80:
        lines = [text]
    else:  # two balanced lines
        k = min(range(1, len(words)), key=lambda k: max(d.textlength(" ".join(words[:k]), font=f),
                                                         d.textlength(" ".join(words[k:]), font=f)))
        lines = [" ".join(words[:k]), " ".join(words[k:])]
    ph = 50 + 60 * len(lines)
    panel = rounded((pw, ph), 38, NAVY + (228,), outline=GOLD + (255,), width=4)
    y = 25
    for ln in lines:
        t = text_sprite(ln, f, GOLD + (255,) if ln is lines[-1] else (255, 255, 255, 255), pad=4)
        panel.alpha_composite(t, ((pw - t.width) // 2, y + (60 - t.height) // 2)); y += 60
    return shadowed(panel, radius=12, offset=(0, 6), pad=14)

def build_cta_line(text):
    p = rounded((PANEL_W, 120), 40, NAVY + (232,), outline=GOLD + (255,), width=5)
    t = text_sprite(text, mont(40, "Bold"), (255, 255, 255, 255), pad=4)
    if t.width > PANEL_W - 60:
        t = t.resize((PANEL_W - 60, round(t.height * (PANEL_W - 60) / t.width)), Image.LANCZOS)
    p.alpha_composite(t, ((PANEL_W - t.width) // 2, (120 - t.height) // 2))
    return shadowed(p, radius=14, offset=(0, 8), pad=12)

def build_cta_pill(word):
    e = emoji_sprite("💬", 78)
    t = text_sprite(f"«{word}»", mont(62, "ExtraBold"), NAVY + (255,), pad=4)
    pw, ph = e.width + t.width + 110, 140
    p = rounded((pw, ph), 70, (255, 255, 255, 250), outline=GOLD + (255,), width=6)
    p.alpha_composite(e, (40, (ph - e.height) // 2))
    p.alpha_composite(t, (40 + e.width + 30, (ph - t.height) // 2))
    return shadowed(p, radius=14, offset=(0, 8), pad=16)

DIGIT_FONT = None
def timer_sprite(frac, digit, pop):
    S = 2; R = 88
    size = 2 * R + 30
    im = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = size * S // 2
    d.ellipse((c - R * S, c - R * S, c + R * S, c + R * S), fill=(255, 255, 255, 30), outline=(255, 255, 255, 70), width=12 * S)
    if frac > 0:
        d.arc((c - R * S, c - R * S, c + R * S, c + R * S), -90, -90 + 360 * frac, fill=GOLD + (255,), width=14 * S)
    im = im.resize((size, size), Image.LANCZOS)
    ds = text_sprite(digit, DIGIT_FONT, (255, 255, 255, 255), pad=6)
    sc = 1 + 0.35 * (1 - ease_out_cubic(pop))
    ds = ds.resize((max(1, round(ds.width * sc)), max(1, round(ds.height * sc))), Image.BILINEAR)
    im.alpha_composite(ds, ((size - ds.width) // 2, (size - ds.height) // 2))
    return im

# ---------------------------------------------------------------- compositing helpers
def put(base, sp, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        sp = sp.resize((max(1, round(sp.width * scale)), max(1, round(sp.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        sp = sp.copy()
        sp.putalpha(sp.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = round(cx - sp.width / 2), round(cy - sp.height / 2)
    l, t = max(0, -x), max(0, -y)
    r, b = min(sp.width, W - x), min(sp.height, H - y)
    if r <= l or b <= t:
        return
    if (l, t, r, b) != (0, 0, sp.width, sp.height):
        sp = sp.crop((l, t, r, b))
    base.alpha_composite(sp, (x + l, y + t))

def sparkles(base, cx, cy, t, seed):
    """Burst of sparkles, clipped to the answer panel so it never reaches the face or unsafe area."""
    if t < 0 or t > 1.4:
        return
    rng = np.random.default_rng(seed)
    px, py = PANEL_CX - PANEL_W // 2, PANEL_CY - PANEL_H // 2
    layer = Image.new("RGBA", (PANEL_W, PANEL_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = cx - px, cy - py
    p = ease_out_cubic(t / 1.4)
    for k in range(46):
        ang = rng.uniform(0, 2 * math.pi)
        spd = rng.uniform(160, 430)
        x = cx + math.cos(ang) * spd * p
        y = cy + math.sin(ang) * spd * p * 0.45 + 50 * p * p
        a = int(255 * (1 - t / 1.4))
        r = rng.uniform(3, 8) * (1 - 0.5 * t / 1.4)
        col = [GOLD, (255, 255, 255), (255, 120, 90), (120, 210, 255)][k % 4]
        if k % 3 == 0:  # 4-point star
            d.polygon([(x, y - 2.4 * r), (x + r * .6, y), (x, y + 2.4 * r), (x - r * .6, y)], fill=col + (a,))
            d.polygon([(x - 2.4 * r, y), (x, y - r * .6), (x + 2.4 * r, y), (x, y + r * .6)], fill=col + (a,))
        else:
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))
    if t < 0.7:  # expanding ring flash
        rr = 50 + 340 * ease_out_cubic(t / 0.7)
        d.ellipse((cx - rr, cy - rr * 0.38, cx + rr, cy + rr * 0.38), outline=(255, 240, 200, int(220 * (1 - t / 0.7))), width=6)
    mask = rounded((PANEL_W, PANEL_H), 44, (255, 255, 255, 255)).getchannel("A")
    layer.putalpha(Image.fromarray(np.minimum(np.asarray(layer.getchannel("A")), np.asarray(mask))))
    base.alpha_composite(layer, (px, py))

# ---------------------------------------------------------------- SFX (synthesised)
def env_exp(n, tau): return np.exp(-np.arange(n) / (tau * SR))

def sfx_pop():
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = 950 * np.exp(-t * 18) + 260
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.035)
    s[:int(0.004 * SR)] += np.random.default_rng(1).normal(0, 0.4, int(0.004 * SR))
    return s * 0.55

def sfx_tick(high=False):
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = 2100 if high else 1500
    s = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * env_exp(n, 0.012)
    s += np.sin(2 * np.pi * 180 * t) * env_exp(n, 0.02) * 0.6
    return s * 0.42

def sfx_whoosh(dur=0.55):
    n = int(dur * SR)
    noise = np.random.default_rng(3).normal(0, 1, n)
    # sweep a one-pole lowpass cutoff upward
    out = np.zeros(n); y = 0.0
    cut = np.linspace(0.02, 0.35, n)
    for i in range(n):
        y += cut[i] * (noise[i] - y); out[i] = y
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return out / np.abs(out).max() * e * 0.30

def sfx_ding():
    n = int(1.8 * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f, a, tau in [(1046.5, 1.0, 0.7), (1568, 0.55, 0.5), (2093, 0.35, 0.35), (3136, 0.2, 0.2)]:
        s += a * np.sin(2 * np.pi * f * t) * np.exp(-t / tau)
    # little sparkle arpeggio
    for k, f in enumerate([1318.5, 1568, 2093, 2637]):
        st = int((0.07 + 0.06 * k) * SR); m = n - st
        s[st:] += 0.22 * np.sin(2 * np.pi * f * t[:m]) * np.exp(-t[:m] / 0.18)
    s *= np.minimum(1, t / 0.004)
    return s / np.abs(s).max() * 0.45

def sfx_swoosh_out(): return sfx_whoosh(0.35)[::-1] * 0.6

SFX_LEVEL = 0.20   # SFX bus level relative to the synthesised peaks (voice is normalised to -14 LUFS)
SFX = dict(pop=sfx_pop(), tick=sfx_tick(), tick_hi=sfx_tick(True), whoosh=sfx_whoosh(), ding=sfx_ding(),
           out=sfx_swoosh_out())

# ---------------------------------------------------------------- per video
VOICE_CHAIN = ("highpass=f=75,afftdn=nf=-30:tn=1,equalizer=f=250:t=q:w=1.2:g=-2.5,"
               "equalizer=f=3200:t=q:w=1.4:g=4,equalizer=f=8000:t=q:w=1:g=1.5,"
               "acompressor=threshold=-26dB:ratio=3.5:attack=6:release=150:makeup=8dB")
_VOICE = {}
def voice_wav(src=None):
    src = src or SRC
    if src in _VOICE: return _VOICE[src]
    import json, re
    out = _VOICE[src] = os.path.join(OUT_DIR, f".voice{len(_VOICE)}.wav")
    os.makedirs(OUT_DIR, exist_ok=True)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-vn", "-af",
                           VOICE_CHAIN + ",loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]*\}", meas)[-1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-af", VOICE_CHAIN + "," + ln,
                    "-ac", "2", "-ar", str(SR), out], check=True)
    return out

def media_duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)

def load_audio(start, end, src=None):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start}", "-to", f"{end}", "-i", voice_wav(src), "-vn", "-ac", "2",
                          "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768

def render(vi):
    global DIGIT_FONT, LANG
    DIGIT_FONT = mont(100, "ExtraBold")
    start, end, prs, LANG = VIDEOS[vi]
    cta_src = CTA_SRC.get(LANG)
    cta = {**CTA[LANG], **CTA_OVERRIDE.get(vi, {})}
    # freezes (source time, duration) so every timer gets its full 3 s before the name is spoken
    freezes = []
    for pr in prs:
        ts = pr["lend"] + 0.05
        deficit = ts + TIMER - pr["yes"]
        if deficit > 0.02:  # freeze the picture inside the silent gap so the timer gets a full 3 s
            freezes.append(((pr["lend"] + pr["yes"]) / 2, deficit))
        else:
            ts = pr["yes"] - TIMER
        pr["ts"] = ts
    freezes.append((end, END_HOLD))

    def s2o(t):  # source -> output time
        return (t - start) + sum(d for ft, d in freezes if ft < t - 1e-9)

    def o2s(t):  # output -> source time
        acc = 0.0
        for ft, d in freezes:
            o_ft = ft - start + acc
            if t < o_ft:
                break
            if t < o_ft + d:
                return ft
            acc += d
        return start + t - acc

    quiz_total = (end - start) + sum(d for _, d in freezes)
    parts = [(a, min(b, media_duration(cta_src))) for a, b in cta["parts"]] if cta_src else []
    cta_len = sum(b - a for a, b in parts)
    def c2o(t_orig):  # CTA source time -> time inside the trimmed CTA
        acc = 0.0
        for a, b in parts:
            if t_orig <= b: return acc + max(0.0, t_orig - a)
            acc += b - a
        return acc
    def o2c(ct):      # time inside the trimmed CTA -> CTA source time
        acc = 0.0
        for a, b in parts:
            if ct < acc + (b - a): return a + ct - acc
            acc += b - a
        return parts[-1][1] - 1e-3
    joins = [sum(b - a for a, b in parts[:k]) for k in range(1, len(parts))]
    lead = cta["lead"] if cta_src else 0.0
    total = quiz_total + (lead + cta_len + CTA_TAIL if cta_src else 0.0)
    intro_len = (INTRO[1] - INTRO[0]) if vi in INTRO_FOR else 0.0
    nfr = int(round((total + intro_len) * FPS))

    # ---------------- build per-prophet events in output time
    title = build_title()
    apanel = build_answer_panel()
    items = []
    for k, pr in enumerate(prs):
        n = len(pr["words"])
        cw = 292 if n == 3 else 222
        gap = 20 if n == 3 else 12
        cards = [card_sprite(e, a, tr(r), cw) for e, a, r, _ in pr["words"]]
        row_w = n * cw + (n - 1) * gap
        xs = [(W - row_w) / 2 + cw / 2 + i * (cw + gap) for i in range(n)]
        t_on = [s2o(t) for *_, t in pr["words"]]
        nxt = s2o(prs[k + 1]["words"][0][3]) - 0.40 if k + 1 < len(prs) else total + 10
        items.append(dict(cards=cards, xs=xs, t_on=t_on, L=s2o(pr["L"]), ts=s2o(pr["ts"]),
                          reveal=s2o(pr["yes"]), out=nxt, ans=build_answer(pr), badge=build_badge(k + 1, len(prs))))

    # ---------------- audio
    seg = load_audio(start, end)
    pieces, cur = [], start
    for ft, d in freezes:
        a, b = int(round((cur - start) * SR)), int(round((min(ft, end) - start) * SR))
        pieces.append(seg[a:b]); pieces.append(np.zeros((int(round(d * SR)), 2), np.float32))
        cur = ft
    audio = np.concatenate(pieces)[:int(round(quiz_total * SR))]
    audio = np.concatenate([audio, np.zeros((max(0, int(round(quiz_total * SR)) - len(audio)), 2), np.float32)])
    if cta_src:
        chunks = []
        for a, b in parts:
            ch = load_audio(a, b, cta_src)
            nf = int(0.015 * SR); ch[:nf] *= np.linspace(0, 1, nf)[:, None]; ch[-nf:] *= np.linspace(1, 0, nf)[:, None]
            chunks.append(ch)
        ca = np.concatenate(chunks)
        ne = int(0.08 * SR); ca[-ne:] *= np.linspace(1, 0, ne)[:, None]    # click-free end
        audio = np.concatenate([audio, np.zeros((int(round(lead * SR)), 2), np.float32), ca])
    audio = np.concatenate([audio, np.zeros((max(0, int(total * SR) - len(audio)) + SR, 2), np.float32)])[:int(total * SR)]

    sfx_bus = np.zeros(len(audio), np.float32)
    def add(name, t, gain=1.0):
        s = SFX[name] * gain * SFX_LEVEL; i = int(max(0, t) * SR)
        if i >= len(sfx_bus): return
        m = min(len(s), len(sfx_bus) - i)
        sfx_bus[i:i + m] += s[:m]

    add("whoosh", 0.0, 0.9)
    for it in items:
        for t in it["t_on"]: add("pop", t - 0.06)  # transient lands just before the word
        add("whoosh", it["L"] - 0.15, 0.8)
        for j in range(3):
            add("tick_hi" if j == 2 else "tick", it["ts"] + j)
        add("ding", it["reveal"])
        if it["out"] < quiz_total: add("out", it["out"], 0.8)
    if cta_src:
        add("whoosh", quiz_total - 0.2, 0.6)
        cta_write = quiz_total + lead + c2o(cta["write_at"])
        add("pop", cta_write - 0.06, 0.8)
    # side-chain ducking: SFX drop ~12 dB while the voice is active (fast attack, slow release)
    hop = SR // 100
    mono = np.abs(audio.mean(1))
    nh = len(mono) // hop
    rms = np.sqrt((mono[:nh * hop].reshape(nh, hop) ** 2).mean(1))
    act = (rms > 0.03).astype(np.float32)
    g = np.empty(nh, np.float32); cur = 0.0
    for i, a in enumerate(act):
        cur = cur + (a - cur) * (0.6 if a > cur else 0.06)
        g[i] = 1 - 0.75 * cur
    gain = np.repeat(g, hop)
    gain = np.concatenate([gain, np.full(len(sfx_bus) - len(gain), gain[-1] if len(gain) else 1, np.float32)])
    audio += (sfx_bus * gain)[:, None]
    peak = np.abs(audio).max()
    if peak > 0.89: audio *= 0.89 / peak
    if intro_len:
        ia = load_audio(*INTRO)[:int(round(intro_len * SR))]
        nf = int(0.03 * SR); ia[:nf] *= np.linspace(0, 1, nf)[:, None]; ia[-nf:] *= np.linspace(1, 0, nf)[:, None]
        audio = np.concatenate([ia, audio])
    os.makedirs(OUT_DIR, exist_ok=True)
    wav_path = os.path.join(OUT_DIR, f".audio{vi}.wav")
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())

    # ---------------- video
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start}", "-to", f"{end + CTA_XFADE + 0.5}", "-i", SRC, "-an",
                            "-vf", QUIZ_VF, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                           stdout=subprocess.PIPE)
    out_path = os.path.join(OUT_DIR, f"video_{vi + 1}.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", wav_path, "-c:v", "libx264", "-preset", "medium",
                            "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    fsz = W * H * 3
    src_idx, frame = -1, None
    if cta_src:
        # colour-match the CTA clip to the quiz footage with a generated 3D LUT
        lut = os.path.join(OUT_DIR, f".cta_{LANG}.cube")
        if not os.path.exists(lut):
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "make_lut.py"),
                            SRC, cta_src, lut], check=True, capture_output=True)
        zoom, cx = cta["frame"]
        sw, sh = 2 * round(W * zoom / 2), 2 * round(H * zoom / 2)
        cdec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{parts[0][0]}", "-i", cta_src, "-an",
                                 "-vf", f"fps={FPS},scale={sw}:{sh},crop={W}:{H}:{cx}:{(sh - H) // 2},lut3d={lut}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                                stdout=subprocess.PIPE)
        c_head, c_line, c_pill = build_cta_head(cta["head"]), build_cta_line(cta["line"]), build_cta_pill(cta["word"])
        c_idx, c_frame, last_ov, held = -1, None, None, {}

    if intro_len:
        idec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{INTRO[0]}", "-to", f"{INTRO[1] + 0.5}", "-i", SRC,
                                 "-an", "-vf", QUIZ_VF, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"],
                                stdout=subprocess.PIPE)
        i_idx, i_frame = -1, None
    audit = dict(frames=0, outside=0, head=0, worst=None)
    def check(ov):
        a = ov.getchannel("A").point(lambda v: 255 if v > 24 else 0)
        bb = a.getbbox(); audit["frames"] += 1
        if not bb: return
        x0, y0, x1, y1 = bb
        bad = x0 < SAFE_L or y0 < SAFE_TOP or x1 > SAFE_R or y1 > SAFE_BOTTOM
        low = a.crop((SAFE_R_LOW, 1173, W, H)).getbbox()
        if bad or low:
            audit["outside"] += 1; audit["worst"] = (round(f / FPS, 2), bb)
            for k, v in (("left", x0 < SAFE_L), ("top", y0 < SAFE_TOP), ("right", x1 > SAFE_R),
                         ("bottom", y1 > SAFE_BOTTOM), ("buttons", bool(low))):
                if v: audit[k] = audit.get(k, 0) + 1
            if low: audit["buttons_box"] = tuple(n + o for n, o in zip(low, (SAFE_R_LOW, 1173, SAFE_R_LOW, 1173)))
        if a.crop(HEAD_BOX).getbbox():
            audit["head"] += 1

    for f in range(nfr):
        t = f / FPS
        if t < intro_len:
            # ---------------- spoken intro with the title popping in
            want = int(t * FPS)
            while i_idx < want:
                buf = idec.stdout.read(fsz)
                if len(buf) < fsz: break
                i_frame, i_idx = buf, i_idx + 1
            base = Image.frombuffer("RGB", (W, H), i_frame).convert("RGBA")
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            put(ov, title, W / 2, TITLE_CY, scale=0.85 + 0.15 * ease_out_cubic(t / 0.5), alpha=clamp(t / 0.3))
            check(ov); base.alpha_composite(ov)
            enc.stdin.write(base.convert("RGB").tobytes())
            continue
        t -= intro_len
        if cta_src and t >= quiz_total:
            # ---------------- call-to-action clip (cross-fades in from the last quiz frame)
            ct = t - quiz_total
            pt = min(max(0.0, ct - lead), cta_len - 1e-3)          # time inside the trimmed CTA
            want = int(round((o2c(pt) - parts[0][0]) * FPS))       # frame index in the decoded CTA source
            while c_idx < want:
                buf = cdec.stdout.read(fsz)
                if len(buf) < fsz: break
                c_frame, c_idx = buf, c_idx + 1
            base = Image.frombuffer("RGB", (W, H), c_frame).convert("RGBA")
            for j in joins:   # dissolve over the jump cut between parts
                if pt < j - 0.5 / FPS: held[j] = base.copy()
                elif pt < j + PART_XFADE and j in held:
                    x = clamp((pt - j) / PART_XFADE)
                    base = Image.blend(held[j], base, x * x * (3 - 2 * x))
            if ct < CTA_XFADE and last_ov is not None:
                # quiz footage keeps playing underneath while it dissolves into the CTA
                want_q = int(round((end - start + ct) * FPS))
                while src_idx < want_q:
                    buf = dec.stdout.read(fsz)
                    if len(buf) < fsz: break
                    frame, src_idx = buf, src_idx + 1
                q = Image.frombuffer("RGB", (W, H), frame).convert("RGBA")
                q.alpha_composite(last_ov)
                x = clamp(ct / CTA_XFADE)
                base = Image.blend(q, base, x * x * (3 - 2 * x))
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            hp = ct - 0.3
            if hp > 0:
                put(ov, c_head, W / 2, TITLE_CY + 20, scale=0.85 + 0.15 * ease_out_back(hp / 0.45, 1.4),
                    alpha=clamp(hp / 0.25))
            wt = t - cta_write
            lt = wt + 0.6
            if lt > 0:
                put(ov, c_line, PANEL_CX, 1380, scale=0.85 + 0.15 * ease_out_cubic(lt / 0.35), alpha=clamp(lt / 0.2))
            if wt > 0:
                pulse = 1 + 0.045 * math.sin(max(0, wt - 0.5) * 6) if wt > 0.5 else 1
                put(ov, c_pill, PANEL_CX, 1555, scale=ease_out_back(wt / 0.5, 2.0) * pulse, alpha=clamp(wt / 0.12))
            check(ov); base.alpha_composite(ov)
            enc.stdin.write(base.convert("RGB").tobytes())
            continue
        want = int(round((o2s(t) - start) * FPS))
        while src_idx < want:
            buf = dec.stdout.read(fsz)
            if len(buf) < fsz: break
            frame, src_idx = buf, src_idx + 1
        base = Image.frombuffer("RGB", (W, H), frame).convert("RGBA")
        if intro_len and t < INTRO_XFADE:   # soften the cut from the intro
            x = clamp(t / INTRO_XFADE)
            base = Image.blend(Image.frombuffer("RGB", (W, H), i_frame).convert("RGBA"), base, x * x * (3 - 2 * x))

        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        # title (pops in place at start; already on screen after an intro)
        if intro_len:
            put(ov, title, W / 2, TITLE_CY)
        else:
            put(ov, title, W / 2, TITLE_CY, scale=0.85 + 0.15 * ease_out_cubic(t / 0.5), alpha=clamp(t / 0.3))

        for it in items:
            if t < it["t_on"][0] - 0.3 or t > it["out"] + 0.35:
                continue
            fo = 1 - ease_in_cubic((t - it["out"]) / 0.3) if t > it["out"] else 1.0
            fo_dy = 0 if t <= it["out"] else -60 * ease_in_cubic((t - it["out"]) / 0.3)
            fo_sc = 1 if t <= it["out"] else 1 - 0.12 * ease_in_cubic((t - it["out"]) / 0.3)
            # question badge, tucked under the title
            pb = ease_out_back((t - (it["t_on"][0] - 0.3)) / 0.35, 1.5)
            put(ov, it["badge"], W / 2, TITLE_CY + 106, scale=pb * fo_sc, alpha=fo)
            # emoji cards, one per spoken word (above the head)
            for c, x, ton in zip(it["cards"], it["xs"], it["t_on"]):
                lt = t - ton
                if lt < 0: continue
                sc = ease_out_back(lt / 0.42, 1.3)
                wob = math.sin(lt * 2.6 + x) * 3 if lt > 0.42 else 0
                put(ov, c, x, CARD_CY + wob + 30 * (1 - ease_out_cubic(lt / 0.3)) + fo_dy, scale=sc * fo_sc,
                    alpha=clamp(lt / 0.12) * fo)
            # answer panel (below the head, left of the Reels buttons)
            if t >= it["L"] - 0.15:
                lt = t - (it["L"] - 0.15)
                psc = (0.85 + 0.15 * ease_out_cubic(lt / 0.35)) * fo_sc
                put(ov, apanel, PANEL_CX, PANEL_CY, scale=psc, alpha=clamp(lt / 0.2) * fo)
                cy = CONTENT_CY
                if t < it["reveal"] + 0.25:
                    el = clamp(t - it["ts"], 0, TIMER)
                    remain = TIMER - el
                    digit = str(max(1, math.ceil(remain - 1e-6))) if t < it["reveal"] else "1"
                    pop = (el % 1.0) / 0.35 if t >= it["ts"] else 1.0
                    ts_sp = timer_sprite(remain / TIMER, digit, pop)
                    sc = 1.0 if t < it["reveal"] else 1 - ease_in_cubic((t - it["reveal"]) / 0.25)
                    put(ov, ts_sp, PANEL_CX, cy, scale=sc * ease_out_cubic(lt / 0.4), alpha=fo)
                if t >= it["reveal"]:
                    rt = t - it["reveal"]
                    sparkles(ov, PANEL_CX, cy, rt, int(it["reveal"] * 100))
                    sc = ease_out_back(rt / 0.5, 1.5)
                    pulse = 1 + 0.02 * math.sin(rt * 5) if rt > 0.5 else 1
                    put(ov, it["ans"], PANEL_CX, cy, scale=sc * pulse * fo_sc, alpha=clamp(rt / 0.12) * fo)
        if cta_src and t + 1.5 / FPS >= quiz_total:
            last_ov = ov.copy()
        check(ov); base.alpha_composite(ov)
        enc.stdin.write(base.convert("RGB").tobytes())
        if f % 150 == 0:
            print(f"video {vi + 1}: frame {f}/{nfr}", flush=True)
    enc.stdin.close(); enc.wait(); dec.kill()
    if cta_src: cdec.kill()
    if intro_len: idec.kill()
    os.remove(wav_path)
    print("done", out_path, f"{total + intro_len:.2f}s", "| safe-zone audit:", audit)

for vi in (ONLY or range(len(VIDEOS))):
    render(vi)
for _p in list(_VOICE.values()) + [os.path.join(OUT_DIR, f".cta_{k}.cube") for k in CTA]:
    if os.path.exists(_p): os.remove(_p)
