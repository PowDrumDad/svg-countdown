# Author: TJ Cabrera
# Date: 2025-08-27  (Generated at runtime)
# OS: Windows
# Platform: os.name='nt', sys.platform='win32'
# Python version: import sys; sys.version

import os
import io
import tkinter as tk
from PIL import Image, ImageTk
import cairosvg

class CountdownApp(tk.Tk):
    def __init__(self, assets_dir):
        super().__init__()
        self.title("SVG Countdown")
        self.overrideredirect(True)
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        self.geometry(f"{screen_width}x{screen_height}+0+0")
        self.configure(bg='white')
        self.attributes('-transparentcolor', 'white')
        self.assets_dir = assets_dir

        # Sort SVG files numerically in descending order for countdown
        self.svg_files = sorted(
            [f for f in os.listdir(self.assets_dir) if f.lower().endswith('.svg')],
            key=lambda x: int(''.join(filter(str.isdigit, x))),
            reverse=True
        )
        self.current_index = 0

        self.image_label = tk.Label(self, bg='white')
        self.image_label.pack(expand=True, fill='both')

        self.after(100, self.countdown_step)

    def countdown_step(self):
        if self.current_index < len(self.svg_files):
            svg_path = os.path.join(self.assets_dir, self.svg_files[self.current_index])
            png_data = cairosvg.svg2png(url=svg_path)
            image = Image.open(io.BytesIO(png_data))
            photo = ImageTk.PhotoImage(image)
            self.image_label.config(image=photo)
            self.image_label.image = photo  # Keep reference
            self.current_index += 1
            self.after(1500, self.countdown_step)
        else:
            self.image_label.config(image='', text="Done!", fg="green", font=("Arial", 48, "bold"))

if __name__ == "__main__":
    assets_folder = os.path.join(os.path.dirname(__file__), "assets")
    app = CountdownApp(assets_folder)
    app.mainloop()