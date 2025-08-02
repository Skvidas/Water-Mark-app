import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont
import os

def upload_and_watermark():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")]
    )
    if not file_path:
        return

    try:
        image = Image.open(file_path).convert("RGBA")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("arial.ttf", 40)
        text = entry.get()
        text_color = "gray"

        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = image.width - text_width - 10
        y = image.height - text_height - 10

        draw.text((x, y), text, font=font, fill=text_color)
        tk_image = ImageTk.PhotoImage(image)
        label.config(image=tk_image)
        label.image = tk_image
        base, ext = os.path.splitext(file_path)
        new_path = f"{base}_watermarked{ext}"
        image = image.convert("RGB")
        image.save(new_path)
        messagebox.showinfo("Success", f"Watermarked image saved as:\n{new_path}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Watermark App")

entry = tk.Entry(root, font=("Arial", 14))
entry.insert(0, "Your Watermark")
entry.pack(pady=10)

btn = tk.Button(root, text="Upload and Watermark Photo", command=upload_and_watermark)
btn.pack(pady=10)

label = tk.Label(root)
label.pack()

root.mainloop()