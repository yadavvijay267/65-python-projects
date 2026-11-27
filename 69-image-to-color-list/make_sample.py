from PIL import Image, ImageDraw

img = Image.new("RGB", (400, 300), (255, 255, 255))
d = ImageDraw.Draw(img)
colors = [(220, 50, 50), (50, 180, 80), (50, 90, 220), (250, 200, 40), (150, 60, 180),
          (255, 140, 0), (0, 180, 180), (90, 90, 90), (255, 120, 180), (30, 30, 120)]
for i, c in enumerate(colors):
    x = (i % 5) * 80
    y = (i // 5) * 150
    d.rectangle([x, y, x + 79, y + 149], fill=c)
img.save("sample_image.png")
print("Created sample_image.png")
