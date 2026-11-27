from PIL import Image, ImageDraw

img = Image.new("RGB", (800, 500), (70, 130, 180))
d = ImageDraw.Draw(img)
d.rectangle([60, 60, 740, 440], outline=(255, 255, 255), width=4)
d.ellipse([300, 150, 500, 350], fill=(255, 200, 60))
img.save("sample_image.jpg")
print("Created sample_image.jpg")
