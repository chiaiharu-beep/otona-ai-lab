"""Render the three PF-01 cards with the shared fonts and motifs."""

from pathlib import Path
import runpy

from PIL import Image, ImageDraw


FOLDER = Path(__file__).resolve().parent
STYLE = runpy.run_path(str(FOLDER.parent / "render.py"))
CREAM, SAGE, MILK, DARK = (STYLE[key] for key in ("cream", "sage", "milk", "dark"))
put, rect, line, disc, detail, load_font = (
    STYLE[key] for key in ("put", "rect", "line", "disc", "detail", "load_font")
)
WIDTH, HEIGHT = 1080, 1350


def centered(image, y, copy, size, serif=False, bold=False):
    face = load_font(size, "Serif" if serif else "Sans", "Bold" if bold else "Regular")
    length = ImageDraw.Draw(image).textlength(copy, font=face)
    assert length <= 892, copy
    put(image, round((WIDTH - length) / 2), y, copy, size, serif=serif, bold=bold)


def draw_cup(image):
    disc(image, 534, 444, 100, MILK, DARK, 5)
    disc(image, 609, 447, 25, CREAM, DARK, 5)
    disc(image, 534, 444, 72, CREAM, DARK, 5)
    disc(image, 534, 444, 55, DARK)
    ImageDraw.Draw(image).arc((502, 418, 565, 470), 20, 138, fill=MILK, width=5)


def render_card(filename, heading, copy, motif, accent):
    image = Image.new("RGB", (WIDTH, HEIGHT), CREAM)
    rect(image, (65, 65, 1015, 1285), None, 25, SAGE, 5)
    centered(image, 175, heading, 55, bold=True)
    line(image, 483, 266, 597, 266, accent, 7)

    disc(image, 540, 446, 151, accent)
    if motif == "coffee":
        draw_cup(image)
    elif motif == "window":
        detail(image, 426, 351, motif, 1.86)
    else:
        detail(image, 418, 354, motif, 1.87)

    for index, row in enumerate(copy):
        centered(image, 651 + 141 * index, row, 113, serif=True, bold=True)
    line(image, 373, 1052, 707, 1052, MILK, 3)
    centered(image, 1110, "大人のAI自由研究室", 48, bold=True)
    image.save(FOLDER / filename, optimize=True)


if __name__ == "__main__":
    render_card(
        "01-break.png", "休憩時間のお守り", ("ほんの少し、", "私だけの時間。"), "coffee", SAGE
    )
    render_card(
        "02-after-work.png", "退勤のお守り", ("今日も一日、", "お疲れさま。"), "window", MILK
    )
    render_card(
        "03-before-dinner.png", "夕飯前のお守り", ("家事の前に、", "私にもひと息。"), "plate", SAGE
    )
