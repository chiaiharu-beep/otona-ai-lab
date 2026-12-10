"""Render the PF-01 cover and slide prototypes from the saved source and notes."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
from functools import lru_cache
import re

out = Path(__file__).parent
repo = out.parents[2]
photo = Image.open(out / "coffee-and-notebook.jpg").convert("RGB")
cream, sage, milk, dark, white = "#F6F0E6", "#9BAE98", "#CEB99D", "#455749", "#FFFFFF"
title = ["50代のための", "ひと息ミニ診断BOOK"]
tag = "忙しい毎日に、ちょっと楽しいひと息を。"
draft = (repo / "products/pf01-note-draft.md").read_text()
aw = re.search(
    r"^### 休憩の残り時間\n\n\x60\x60\x60text\n(.*?)\n\x60\x60\x60", draft, re.M | re.S
)[1]
assert aw in (repo / "products/pf01-sales-letter.md").read_text()


@lru_cache
def load_font(n, family="Sans", weight="Regular"):
    return ImageFont.truetype(
        f"/usr/share/fonts/opentype/noto/Noto{family}CJK-{weight}.ttc", n, index=0
    )


def put(im, x, y, t, n, fg=dark, serif=False, bold=False, span=None):
    font = load_font(n, "Serif" if serif else "Sans", "Bold" if bold else "Regular")
    draw = ImageDraw.Draw(im)
    if span is not None:
        assert (
            max(draw.textlength(line, font=font) for line in t.splitlines()) <= span
        ), (t, span)
    box = draw.textbbox((x, y), t, font=font, anchor="lt")
    assert box[2] <= im.width and box[3] <= im.height, (t, box, im.size)
    draw.text((x, y), t, font=font, fill=fg, anchor="lt")


def rect(im, b, fill, rad=0, outline=None, width=2):
    ImageDraw.Draw(im).rounded_rectangle(
        b, radius=rad, fill=fill, outline=outline, width=width
    )


def line(im, x1, y1, x2, y2, color=dark, w=3):
    ImageDraw.Draw(im).line((x1, y1, x2, y2), fill=color, width=w)


def disc(im, x, y, r, fill, outline=None, width=2):
    ImageDraw.Draw(im).ellipse(
        (x - r, y - r, x + r, y + r), fill=fill, outline=outline, width=width
    )


def detail(im, x, y, k, scale=1):
    s = lambda n: round(n * scale)
    xy = lambda xx, yy: (x + s(xx), y + s(yy))
    box = lambda xx, yy, ww, hh: (*xy(xx, yy), *xy(xx + ww, yy + hh))
    if k == "notebook":
        rect(im, box(0, 0, 120, 150), sage, s(12), dark, s(4))
        line(im, *xy(17, 2), *xy(17, 146), dark, s(4))
        rect(im, box(31, 28, 68, 27), cream, s(3))
        line(im, *xy(44, 41), *xy(86, 41), dark, s(3))
        line(im, *xy(29, 128), *xy(104, 128), cream, s(3))
    elif k == "coffee":
        disc(im, *xy(64, 64), s(62), milk, dark, s(3))
        disc(im, *xy(104, 54), s(17), cream, dark, s(4))
        disc(im, *xy(61, 60), s(45), cream, dark, s(3))
        disc(im, *xy(61, 60), s(35), "#765D46")
        d = ImageDraw.Draw(im)
        d.arc(box(39, 41, 43, 39), 15, 138, fill=milk, width=s(4))
    elif k == "swatches":
        for xx, yy, col in [(35, 34, milk), (82, 32, sage), (60, 78, cream)]:
            disc(im, *xy(xx, yy), s(30), col, dark, s(3))
    elif k == "slips":
        rect(im, box(7, 18, 63, 92), milk, s(8), dark, s(3))
        rect(im, box(59, 6, 63, 93), cream, s(8), dark, s(3))
        disc(im, *xy(90, 47), s(13), sage, dark, s(2))
        for yy in (48, 61, 74):
            line(im, *xy(18, yy), *xy(44, yy), dark, s(2))
    elif k == "window":
        rect(im, box(7, 7, 109, 96), cream, s(10), dark, s(4))
        line(im, *xy(61, 10), *xy(61, 100), dark, s(3))
        line(im, *xy(10, 54), *xy(112, 54), dark, s(3))
        disc(im, *xy(86, 31), s(12), milk)
    elif k == "plate":
        disc(im, *xy(62, 53), s(49), cream, dark, s(4))
        disc(im, *xy(62, 53), s(30), milk, dark, s(2))
        line(im, *xy(126, 17), *xy(126, 87), dark, s(4))
        disc(im, *xy(126, 16), s(9), sage, dark, s(2))
    elif k == "clock":
        disc(im, *xy(56, 55), s(48), cream, dark, s(4))
        line(im, *xy(56, 55), *xy(56, 28), dark, s(5))
        line(im, *xy(56, 55), *xy(77, 64), dark, s(5))
    elif k == "quiz":
        rect(im, box(8, 8, 106, 91), cream, s(11), dark, s(4))
        put(im, *xy(46, 30), "?", s(39), bold=True)


def cover(kind):
    im = Image.new("RGB", (1280, 720), cream)
    if kind == "A":
        im.paste(ImageOps.fit(photo, (449, 598)), (778, 61))
        line(im, 87, 177, 177, 177, sage, 9)
        put(im, 85, 218, title[0], 54, serif=True, bold=True)
        put(im, 85, 317, title[1], 61, serif=True, bold=True, span=670)
        put(im, 87, 451, tag, 30, span=670)
    elif kind == "B":
        rect(im, (61, 53, 1219, 668), None, 14, sage, 4)
        line(im, 140, 117, 1140, 117, milk, 3)
        line(im, 209, 570, 1070, 570, milk, 3)
        for y, t, n in [(172, title[0], 63), (284, title[1], 81), (441, tag, 35)]:
            q = ImageDraw.Draw(im).textlength(
                t,
                font=load_font(
                    n, "Serif" if y < 400 else "Sans", "Bold" if y < 400 else "Regular"
                ),
            )
            put(im, round((1280 - q) / 2), y, t, n, serif=y < 400, bold=y < 400)
    elif kind == "C":
        line(im, 88, 107, 1193, 107, sage, 6)
        put(im, 84, 163, title[0], 54, serif=True, bold=True)
        put(im, 82, 254, title[1], 66, serif=True, bold=True, span=745)
        put(im, 85, 391, tag, 32, span=701)
        rect(im, (847, 163, 1168, 561), white, 33)
        detail(im, 893, 208, "swatches", 1.18)
        detail(im, 1008, 270, "coffee", 0.79)
        detail(im, 876, 371, "slips", 1.12)
        for x, c in [(91, sage), (132, milk), (173, dark)]:
            disc(im, x, 567, 10, c)
    elif kind == "D":
        rect(im, (61, 53, 1219, 668), None, 14, sage, 4)
        for y, text, size, serif, bold in [
            (108, "大人のAI自由研究室", 29, False, True),
            (185, title[0], 58, True, True),
            (274, title[1], 78, True, True),
            (404, tag, 34, False, False),
            (476, "3つの場面・9つの小さな遊び", 29, False, False),
        ]:
            font = load_font(
                size, "Serif" if serif else "Sans", "Bold" if bold else "Regular"
            )
            text_width = ImageDraw.Draw(im).textlength(text, font=font)
            put(
                im,
                round((1280 - text_width) / 2),
                y,
                text,
                size,
                serif=serif,
                bold=bold,
            )
        detail(im, 635, 550, "notebook", 0.52)
        detail(im, 568, 573, "coffee", 0.52)
    return im


def background():
    im = Image.new("RGB", (1080, 1350), cream)
    line(im, 86, 86, 994, 86, sage, 5)
    return im


def label(im, h, y=141):
    put(im, 86, y, h, 64, serif=True, bold=True, span=910)


def slides():
    out = []
    im = background()
    put(im, 86, 180, title[0], 61, serif=True, bold=True)
    put(im, 83, 289, title[1], 75, serif=True, bold=True, span=912)
    put(im, 87, 448, tag, 42, span=910)
    rect(im, (87, 579, 993, 1204), white, 29)
    im.paste(ImageOps.fit(photo, (810, 544)), (135, 620))
    out.append(im)

    im = background()
    label(im, "合間に、ひと息")
    put(im, 86, 263, "今の場面から、気になる一問を。", 52)
    for i, (t, k, col) in enumerate(
        [
            ("パートの休憩中", "clock", sage),
            ("仕事が終わったら", "window", milk),
            ("夕飯の支度の前", "plate", sage),
        ]
    ):
        y = 398 + i * 239
        rect(im, (86, y, 994, y + 196), white, 22)
        disc(im, 219, y + 98, 79, col)
        detail(im, 168, y + 45, k, 0.89)
        put(im, 351, y + 73, t, 52, span=610)
    out.append(im)

    im = background()
    label(im, "3章・全9問")
    chapter_names = (
        "第1章　パートの休憩時間",
        "第2章　仕事が終わったら",
        "第3章　夕飯の支度をする前に",
    )
    question_titles = re.findall(r"^### (.+)$", draft, re.M)
    assert len(question_titles) == 9
    chapters = [
        (heading, question_titles[index * 3 : index * 3 + 3])
        for index, heading in enumerate(chapter_names)
    ]
    for i, (h, rows) in enumerate(chapters):
        y = 270 + i * 342
        rect(im, (86, y, 994, y + 300), white, 22)
        rect(im, (107, y + 26, 121, y + 80), sage, 7)
        put(im, 151, y + 33, h, 42, bold=True, span=812)
        for j, row in enumerate(rows):
            put(im, 151, y + 106 + j * 56, "・" + row, 40, span=795)
    out.append(im)

    im = background()
    label(im, "無料で一問")
    put(im, 87, 244, "休憩の残り時間", 48, bold=True)
    rect(im, (86, 335, 994, 1245), white, 24)
    y = 393
    for row in aw.splitlines():
        if row:
            put(im, 132, y, row, 43, span=818)
            y += 69
        else:
            y += 32
    out.append(im)

    im = background()
    label(im, "どれで遊ぶ？")
    for i, (h, desc, k) in enumerate(
        [
            ("ミニ診断", "過ごし方を一つ選ぶ", "clock"),
            ("クイズ", "道具の形を当てる", "quiz"),
            ("空想", "架空の喫茶店で一品", "coffee"),
            ("おみくじ", "絵札からひと言", "slips"),
        ]
    ):
        y = 275 + i * 244
        rect(im, (88, y, 992, y + 208), white, 20)
        detail(im, 128, y + 62, k, 0.91)
        put(im, 310, y + 36, h, 54, bold=True)
        put(im, 312, y + 115, desc, 43, span=650)
    out.append(im)

    im = background()
    label(im, "全9問")
    rect(im, (86, 273, 994, 474), white, 23)
    put(im, 134, 322, "無料1問", 52, bold=True)
    put(im, 135, 397, "選ぶところから、結果まで。", 43, span=820)
    rect(im, (86, 516, 994, 964), white, 23)
    put(im, 134, 568, "有料8問", 52, bold=True)
    put(im, 135, 645, "既存見本2問と、新規制作6問。", 43, span=811)
    put(im, 135, 728, "既存の2問はThreadsでも", 42, span=813)
    put(im, 135, 788, "無料公開を予定しています。", 42, span=813)
    line(im, 86, 1042, 994, 1042, milk, 4)
    put(im, 87, 1095, "初期検証価格", 45, bold=True)
    put(im, 570, 1068, "390円", 91, serif=True, bold=True)
    out.append(im)
    return out


def save_previews():
    covers = {letter: cover(letter) for letter in "ABCD"}
    for letter, preview in covers.items():
        preview.save(out / f"cover-{letter.lower()}.png", optimize=True)

    comparison = Image.new("RGB", (880, 1072), white)
    for index, letter in enumerate("BD"):
        y = 13 + index * 534
        put(comparison, 23, y + 2, letter, 35, bold=True)
        thumbnail = covers[letter].resize((834, 469), Image.Resampling.LANCZOS)
        comparison.paste(thumbnail, (23, y + 48))
    comparison.save(out / "covers-b-d.png", optimize=True)

    for index, preview in enumerate(slides(), start=1):
        preview.save(out / f"slide-{index:02d}.png", optimize=True)


if __name__ == "__main__":
    save_previews()
