#!/usr/bin/env python3
import argparse
from PIL import Image
import dithering


# GENERATE WEB PALETTE
WEB = []
for r in range(0, 256, 51):
    for g in range(0, 256, 51):
        for b in range(0, 256, 51):
            WEB.append((r, g, b))

TRANSPARENCY_INDEX = 255


def downscale_and_convert(input_path, output_path, max_size):

    img = Image.open(input_path).convert("RGBA")

    w, h = img.size
    longest = max(w, h)
    if longest > max_size:
        scale = max_size / longest
        new_w = max(1, round(w * scale))
        new_h = max(1, round(h * scale))
        img = img.resize((new_w, new_h))

    alpha = img.split()[3]
    mask = alpha.point(lambda a: 255 if a < 128 else 0, mode="L")
    bg = Image.new("RGB", img.size, (255, 255, 255))
    bg.paste(img, mask=alpha)
    img = bg

    result = dithering.dither(img, "bayer8x8", palette=WEB)
    result = result.convert("P", palette=Image.Palette.WEB)

    transparency = Image.new("P", result.size, TRANSPARENCY_INDEX)
    result.paste(transparency, mask=mask)

    result.save(output_path, "GIF", optimize=False, transparency=255)
    print(f"Saved: {output_path} ({result.width}x{result.height})")


def main():
    parser = argparse.ArgumentParser(
        description="Image ditherer"
    )
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument(
        "--size", type=int, default=256, help="Max dimension (default: 256)"
    )
    args = parser.parse_args()
    downscale_and_convert(args.input, args.output, args.size)


if __name__ == "__main__":
    main()
