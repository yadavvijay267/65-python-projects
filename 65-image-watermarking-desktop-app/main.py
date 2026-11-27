"""Image Watermarking Desktop App — Tkinter + Pillow."""
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont, ImageTk


class WatermarkApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Watermarking App")
        self.root.geometry("700x550")
        self.image = None
        self.photo = None
        tk.Label(root, text="Image Watermarking App", font=("Arial", 16, "bold")).pack(pady=10)
        self.text_var = tk.StringVar(value="© My Watermark")
        tk.Label(root, text="Watermark text:").pack()
        tk.Entry(root, textvariable=self.text_var, width=40).pack(pady=5)
        tk.Button(root, text="Upload Image", command=self.upload).pack(pady=5)
        tk.Button(root, text="Add Watermark & Save", command=self.save).pack(pady=5)
        self.canvas_label = tk.Label(root, text="No image loaded")
        self.canvas_label.pack(pady=10)

    def upload(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp *.gif")])
        if not path:
            return
        self.image = Image.open(path).convert("RGBA")
        preview = self.image.copy()
        preview.thumbnail((400, 300))
        self.photo = ImageTk.PhotoImage(preview)
        self.canvas_label.config(image=self.photo, text="")

    def watermarked(self):
        if self.image is None:
            return None
        base = self.image.copy()
        overlay = Image.new("RGBA", base.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", size=max(16, base.width // 12))
        except Exception:
            font = ImageFont.load_default()
        text = self.text_var.get() or "Watermark"
        bbox = draw.textbbox((0, 0), text, font=font)
        x = base.width - (bbox[2] - bbox[0]) - 20
        y = base.height - (bbox[3] - bbox[1]) - 20
        draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0, 100))
        draw.text((x, y), text, font=font, fill=(255, 255, 255, 160))
        return Image.alpha_composite(base, overlay)

    def save(self):
        result = self.watermarked()
        if result is None:
            messagebox.showwarning("No image", "Please upload an image first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")])
        if not path:
            return
        out = result.convert("RGB") if path.lower().endswith((".jpg", ".jpeg")) else result
        out.save(path)
        messagebox.showinfo("Saved", f"Watermarked image saved to {path}")


def main():
    root = tk.Tk()
    WatermarkApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
