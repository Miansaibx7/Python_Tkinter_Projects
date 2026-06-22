import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np

root = tk.Tk()

class ImageEditor:
    def __init__(self, root):
        self.root = root
        self.root.geometry('400x500')
        self.root.title("Image-Editor-Tool")
        self.image_array = None

        # Canvas to display image
        self.canvas = tk.Canvas(self.root, width=300, height=300, bg="gray")
        self.canvas.pack(pady=10)

        # Frame
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=10)

        # Buttons
        self.button_load = tk.Button(self.btn_frame, text="Load Image", width=11, height=2, font=('Arial', 13), command=self.openfile)
        self.button_load.grid(row=0, column=0, padx=5)

        self.button_flip_h = tk.Button(self.btn_frame, text="Flip Horizontal", width=11, height=2, font=('Arial', 13), command=self.flip_horizontal)
        self.button_flip_h.grid(row=0, column=1, padx=5)

        self.button_flip_v = tk.Button(self.btn_frame, text="Flip Vertical", width=11, height=2, font=('Arial', 13), command=self.flip_vertical)
        self.button_flip_v.grid(row=0, column=2, padx=5)

        self.button_rotate = tk.Button(self.btn_frame, text="Rotate 90°", width=11, height=2, font=('Arial', 13), command=self.rotate_image)
        self.button_rotate.grid(row=1, column=0, padx=5)

        self.button_gray = tk.Button(self.btn_frame, text="Grayscale", width=11, height=2, font=('Arial', 13), command=self.to_grayscale)
        self.button_gray.grid(row=1, column=1, padx=5)

        self.button_blur = tk.Button(self.btn_frame, text="Blur", width=11, height=2, font=('Arial', 13), command=self.blur_image)
        self.button_blur.grid(row=1, column=2, padx=5)

    def openfile(self):
        path = filedialog.askopenfilename(filetypes=[('Image File', "*.jpg *.png *.jpeg *.bmp")])
        if path:
            self.original_image = Image.open(path).resize((300, 300))
            self.image_array = np.array(self.original_image)
            self.display_Image(self.original_image)

    def display_Image(self, imag):
        self.tk_image = ImageTk.PhotoImage(imag)
        self.canvas.create_image(0, 0, anchor='nw', image=self.tk_image)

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
            self.image_array = np.stack((gray,) * 3, axis=-1)  # Convert back to 3 channels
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

# Run the application
app = ImageEditor(root)
root.mainloop()
