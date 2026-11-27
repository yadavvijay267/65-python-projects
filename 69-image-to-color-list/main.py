"""Image to Color List — extract the top 10 colours from an image with Pillow."""
import sys
from collections import Counter
from PIL import Image


def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(*rgb)


def top_colors(path, count=10):
    img = Image.open(path).convert("RGB")
    quantized = img.quantize(colors=count, method=Image.MEDIANCUT)
    palette = quantized.getpalette()
    counts = Counter(quantized.getdata())
    result = []
    for idx, freq in counts.most_common(count):
        rgb = tuple(palette[idx * 3:idx * 3 + 3])
        result.append((rgb, rgb_to_hex(rgb), freq))
    return result


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_image.png"
    colors = top_colors(path)
    print(f"Top 10 colors in {path}:\n")
    print(f"{'RGB':<20}{'HEX':<10}{'Pixels'}")
    print("-" * 42)
    for rgb, hexcode, freq in colors:
        print(f"{str(rgb):<20}{hexcode:<10}{freq}")
    print("\nCopy-paste list:")
    print(", ".join(hexcode for _, hexcode, _ in colors))


if __name__ == "__main__":
    main()
