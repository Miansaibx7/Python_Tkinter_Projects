import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np

root = ttk.Window(themename="solar")

class ImageEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image-Editor-Tool")
        self.root.geometry('420x520')
        self.image_array = None

        # Label For Image Upload
        self.label_image = ttk.Label(root, text="Upload an Image", font=('Arial', 14, "bold"), foreground="#FFFFFF")
        self.label_image.pack(pady=5)

        # Canvas for Image
        self.canvas_image = tk.Canvas(root, width=300, height=300, bg='gray')
        self.canvas_image.pack(pady=10)

        # Frame For Buttons
        self.btn_frame = ttk.Frame(self.root)
        self.btn_frame.pack()

        # Buttons
        self.butn_load = ttk.Button(self.btn_frame, text="Load Image", width=13, command=self.openfile, bootstyle="light")
        self.butn_load.grid(row=0, column=0, padx=5, pady=5)

        self.butn_flip_h = ttk.Button(self.btn_frame, text="Flip Horizontal", width=13, command=self.flip_horizontal, bootstyle="light")
        self.butn_flip_h.grid(row=0, column=1, padx=5, pady=5)

        self.butn_flip_v = ttk.Button(self.btn_frame, text="Flip Vertical", width=13, command=self.flip_vertical, bootstyle="light")
        self.butn_flip_v.grid(row=0, column=2, padx=5, pady=5)

        self.butn_rotate = ttk.Button(self.btn_frame, text="Rotate 90°", width=13, command=self.rotate_image, bootstyle="light")
        self.butn_rotate.grid(row=1, column=0, padx=5, pady=5)

        self.butn_gray = ttk.Button(self.btn_frame, text="Grayscale", width=13, command=self.to_grayscale, bootstyle="light")
        self.butn_gray.grid(row=1, column=1, padx=5, pady=5)

        self.butn_blur = ttk.Button(self.btn_frame, text="Blur", width=13, command=self.blur_image, bootstyle="light")
        self.butn_blur.grid(row=1, column=2, padx=5, pady=5)

    def openfile(self):
        path = filedialog.askopenfilename(filetypes=[('Image File', "*.jpg *.png *.jpeg *.bmp")])
        if path:
            self.original_image = Image.open(path).resize((300, 300))
            self.image_array = np.array(self.original_image)
            self.display_Image(self.original_image)

    def display_Image(self, imag):
        self.tk_image = ImageTk.PhotoImage(imag)
        self.canvas_image.create_image(0, 0, anchor='nw', image=self.tk_image)

    def flip_horizontal(self):
        if self.image_array is not None:
            flipped = np.fliplr(self.image_array)
            self.image_array = flipped
            self.display_Image(Image.fromarray(flipped))

    def flip_vertical(self):
        if self.image_array is not None:
            flipped = np.flipud(self.image_array)
            self.image_array = flipped
            self.display_Image(Image.fromarray(flipped))

    def rotate_image(self):
        if self.image_array is not None:
            rotated = np.rot90(self.image_array)
            self.image_array = rotated
            self.display_Image(Image.fromarray(rotated))

    def to_grayscale(self):
        if self.image_array is not None:
            gray = np.mean(self.image_array, axis=2).astype(np.uint8)
            self.image_array = np.stack((gray,) * 3, axis=-1)  # Convert back to RGB
            self.display_Image(Image.fromarray(self.image_array))

    def blur_image(self):
        if self.image_array is not None:
            kernel_size = 3
            pad = kernel_size // 2
            padded = np.pad(self.image_array, ((pad, pad), (pad, pad), (0, 0)), mode='constant')
            blurred = np.zeros_like(self.image_array)

            for i in range(self.image_array.shape[0]):
                for j in range(self.image_array.shape[1]):
                    region = padded[i:i + kernel_size, j:j + kernel_size]
                    blurred[i, j] = np.mean(region, axis=(0, 1))

            self.image_array = blurred
            self.display_Image(Image.fromarray(blurred.astype(np.uint8)))

app = ImageEditor(root)
root.mainloop()
