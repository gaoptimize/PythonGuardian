"""Render deterministic PyGuard PNG branding from simple geometric primitives."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "plugin" / "pyguard" / "assets"
NAVY = "#173B57"
BLUE = "#2C7DA0"
PALE = "#EAF4FA"
LIGHT = "#A9D6E5"
GOLD = "#F4B942"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = Path("C:/Windows/Fonts") / name
    return ImageFont.truetype(str(path), size=size)


def shield(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    left, top, right, bottom = box
    width, height = right - left, bottom - top
    outer = [
        (left + width * 0.5, top),
        (right, top + height * 0.18),
        (right, top + height * 0.52),
        (left + width * 0.82, top + height * 0.84),
        (left + width * 0.5, bottom),
        (left + width * 0.18, top + height * 0.84),
        (left, top + height * 0.52),
        (left, top + height * 0.18),
    ]
    draw.polygon(outer, fill=PALE)
    inset = width * 0.12
    inner = [
        (left + width * 0.5, top + height * 0.11),
        (right - inset, top + height * 0.24),
        (right - inset, top + height * 0.52),
        (left + width * 0.76, top + height * 0.76),
        (left + width * 0.5, top + height * 0.89),
        (left + width * 0.24, top + height * 0.76),
        (left + inset, top + height * 0.52),
        (left + inset, top + height * 0.24),
    ]
    draw.polygon(inner, fill=BLUE)
    cy = top + height * 0.53
    x1, x2 = left + width * 0.31, left + width * 0.43
    x3, x4 = left + width * 0.57, left + width * 0.69
    stroke = max(8, int(width * 0.07))
    draw.line([(x2, cy - width * 0.12), (x1, cy), (x2, cy + width * 0.12)], fill=PALE, width=stroke, joint="curve")
    draw.line([(x3, cy - width * 0.12), (x4, cy), (x3, cy + width * 0.12)], fill=PALE, width=stroke, joint="curve")
    lock_w, lock_h = width * 0.13, height * 0.09
    draw.rounded_rectangle(
        (left + width * 0.5 - lock_w / 2, cy - lock_h / 2, left + width * 0.5 + lock_w / 2, cy + lock_h / 2),
        radius=int(lock_h * 0.3), fill=GOLD,
    )


def save_mark() -> None:
    scale = 2
    image = Image.new("RGB", (512 * scale, 512 * scale), NAVY)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, 512 * scale - 1, 512 * scale - 1), radius=112 * scale, fill=NAVY)
    shield(draw, (96 * scale, 56 * scale, 416 * scale, 456 * scale))
    image.resize((512, 512), Image.Resampling.LANCZOS).save(ASSETS / "pyguard-mark.png", optimize=True)


def save_logo() -> None:
    scale = 2
    image = Image.new("RGB", (1200 * scale, 400 * scale), NAVY)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, 1200 * scale - 1, 400 * scale - 1), radius=64 * scale, fill=NAVY)
    shield(draw, (38 * scale, 22 * scale, 350 * scale, 378 * scale))
    draw.text((410 * scale, 76 * scale), "PyGuard", font=font(142 * scale, True), fill=PALE)
    draw.text((417 * scale, 258 * scale), "Python crash supervision", font=font(42 * scale), fill=LIGHT)
    image.resize((1200, 400), Image.Resampling.LANCZOS).save(ASSETS / "pyguard-logo.png", optimize=True)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    save_mark()
    save_logo()
    print(ASSETS / "pyguard-mark.png")
    print(ASSETS / "pyguard-logo.png")
