"""
Generate an original, stylized portrait of God Emperor Doom.

Requirements:
    pip install pillow

Run:
    python god_emperor_doom.py
    python god_emperor_doom.py --output assets/god_emperor_doom.png
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH, HEIGHT = 1200, 1500


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
        if bold
        else ["DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    )
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


def make_background() -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = image.load()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            glow = max(0.0, 1.0 - math.sqrt(((x - 600) / 760) ** 2 + ((y - 590) / 900) ** 2))
            pixels[x, y] = (
                int(7 + 18 * glow),
                int(9 + 24 * glow),
                int(18 + 38 * glow),
            )
    return image


def draw_doom(output: Path) -> None:
    image = make_background().convert("RGBA")

    # Atmospheric halo behind the ruler.
    halo = Image.new("RGBA", image.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse((230, 120, 970, 930), fill=(27, 145, 125, 75), outline=(66, 220, 183, 150), width=8)
    halo = halo.filter(ImageFilter.GaussianBlur(42))
    image = Image.alpha_composite(image, halo)

    draw = ImageDraw.Draw(image)
    gold = (205, 164, 77, 255)
    bright_gold = (245, 211, 130, 255)
    green = (20, 93, 75, 255)
    dark_green = (7, 37, 34, 255)
    steel = (122, 137, 143, 255)
    shadow = (25, 31, 35, 255)

    # Flowing imperial cape.
    draw.polygon([(390, 550), (190, 720), (75, 1320), (380, 1260), (600, 790),
                  (820, 1260), (1125, 1320), (1010, 720), (810, 550)],
                 fill=(13, 64, 54, 255), outline=gold)
    draw.polygon([(390, 610), (260, 820), (190, 1240), (390, 1150), (540, 770)],
                 fill=(19, 91, 73, 255))
    draw.polygon([(810, 610), (940, 820), (1010, 1240), (810, 1150), (660, 770)],
                 fill=(9, 49, 44, 255))

    # Broad armored shoulders and torso.
    draw.polygon([(390, 555), (260, 650), (315, 850), (430, 820), (480, 720),
                  (720, 720), (770, 820), (885, 850), (940, 650), (810, 555),
                  (720, 510), (480, 510)], fill=steel, outline=gold, width=8)
    draw.polygon([(420, 650), (780, 650), (850, 1210), (350, 1210)],
                 fill=dark_green, outline=gold, width=7)
    draw.polygon([(480, 700), (600, 760), (720, 700), (760, 1120), (440, 1120)],
                 fill=(24, 75, 66, 255), outline=(119, 151, 132, 255), width=5)

    # Shoulder plates.
    draw.polygon([(385, 565), (270, 635), (330, 770), (445, 725), (480, 630)],
                 fill=(73, 91, 91, 255), outline=bright_gold, width=6)
    draw.polygon([(815, 565), (930, 635), (870, 770), (755, 725), (720, 630)],
                 fill=(73, 91, 91, 255), outline=bright_gold, width=6)
    for x in (350, 850):
        draw.ellipse((x - 13, 665, x + 13, 691), fill=bright_gold)

    # Neck and hood/cowl.
    draw.polygon([(500, 430), (700, 430), (735, 590), (465, 590)],
                 fill=(36, 48, 49, 255), outline=gold, width=5)
    draw.polygon([(400, 210), (800, 210), (850, 520), (760, 635),
                  (440, 635), (350, 520)], fill=(10, 50, 44, 255), outline=gold, width=8)

    # Doom's metallic mask: angular, expressionless.
    draw.polygon([(440, 260), (760, 260), (790, 405), (730, 535),
                  (600, 590), (470, 535), (410, 405)],
                 fill=(145, 155, 153, 255), outline=(35, 42, 44, 255), width=10)
    draw.polygon([(455, 290), (600, 325), (745, 290), (720, 430),
                  (600, 550), (480, 430)], fill=(102, 116, 116, 255))
    # Brow, eye slits and nose bridge.
    draw.polygon([(455, 360), (565, 385), (545, 414), (455, 405)], fill=(18, 24, 27, 255))
    draw.polygon([(635, 385), (745, 360), (745, 405), (655, 414)], fill=(18, 24, 27, 255))
    draw.line((600, 350, 600, 510), fill=(205, 213, 202, 255), width=8)
    draw.polygon([(575, 430), (625, 430), (650, 500), (600, 525), (550, 500)],
                 fill=(75, 88, 87, 255), outline=(38, 46, 47, 255), width=4)
    draw.line((520, 535, 600, 555, 680, 535), fill=(39, 47, 47, 255), width=8)
    for y in range(550, 575, 8):
        draw.line((560, y, 640, y), fill=(45, 52, 52, 255), width=3)

    # Crown: unmistakable imperial silhouette.
    draw.polygon([(405, 285), (365, 100), (485, 205), (600, 65),
                  (715, 205), (835, 100), (795, 285)],
                 fill=(35, 47, 45, 255), outline=bright_gold, width=12)
    draw.arc((470, 135, 730, 365), 190, 350, fill=bright_gold, width=9)
    draw.ellipse((575, 170, 625, 220), fill=(24, 208, 165, 255), outline=bright_gold, width=5)
    draw.line((405, 285, 795, 285), fill=bright_gold, width=12)

    # Chest insignia and gold trim.
    draw.polygon([(600, 790), (670, 875), (600, 970), (530, 875)],
                 fill=(13, 37, 34, 255), outline=bright_gold, width=7)
    draw.line((600, 815, 600, 930), fill=bright_gold, width=7)
    draw.line((555, 875, 645, 875), fill=bright_gold, width=7)
    draw.line((425, 690, 475, 1120), fill=gold, width=5)
    draw.line((775, 690, 725, 1120), fill=gold, width=5)

    # Decorative rivets.
    for x, y in [(315, 720), (885, 720), (390, 950), (810, 950), (480, 1160), (720, 1160)]:
        draw.ellipse((x - 8, y - 8, x + 8, y + 8), fill=bright_gold)

    # Typography.
    title_font = load_font(72, True)
    subtitle_font = load_font(27, True)
    title = "GOD EMPEROR DOOM"
    bbox = draw.textbbox((0, 0), title, font=title_font)
    draw.text(((WIDTH - (bbox[2] - bbox[0])) / 2, 1280), title,
              font=title_font, fill=bright_gold, stroke_width=2, stroke_fill=(40, 28, 10, 255))
    subtitle = "ALL WILL BOW"
    bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    draw.text(((WIDTH - (bbox[2] - bbox[0])) / 2, 1380), subtitle,
              font=subtitle_font, fill=(145, 205, 185, 255))

    output.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output, quality=95)
    print(f"Saved artwork to: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a stylized God Emperor Doom portrait.")
    parser.add_argument("--output", type=Path, default=Path("god_emperor_doom.png"),
                        help="Output image path (default: god_emperor_doom.png)")
    args = parser.parse_args()
    draw_doom(args.output)


if __name__ == "__main__":
    main()
