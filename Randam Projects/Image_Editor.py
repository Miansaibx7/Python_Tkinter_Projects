import tkinter as tk
import numpy as np
import matplotlib.pyplot as plot
from PIL import Image,ImageTk
from tkinter import filedialog

# Image Editor & Filter App
# Use NumPy to manipulate pixel data (brightness, contrast, filters)
# Load and save images using PIL or matplotlib
# Tkinter UI: image upload, slider controls, preview, save

class Image_Editor:
    def __init__(self,root):
        self.root = root
        self.root.title("Image Editor")
        self.root.geometry("600x600")
        self.image = None
        self.modified_image = None
        self.brightness = 0
        self.contrast = 1.0
#Buttons
        self.upload_btn = tk.Button(self.root, text="Upload Image", command=self.upload)
        self.upload_btn.pack(pady=10)
# Image Display
        self.image_label = tk.Label(self.root)
        self.image_label.pack(pady=10)
# Sliders
        self.brightness_label = tk.Label(self.root, text="Brightness")
        self.brightness_label.pack()
        self.brightness_slider = tk.Scale(self.root, from_=-100, to=100, orient=tk.HORIZONTAL, command=self.update)
        self.brightness_slider.pack()

        self.contrast_label = tk.Label(self.root, text="Contrast")
        self.contrast_label.pack()
        self.contrast_slider = tk.Scale(self.root, from_=0.5, to=2.0, resolution=0.1, orient=tk.HORIZONTAL, command=self.update)
        self.contrast_slider.pack()

# Filter Buttons
        self.grayscale_btn = tk.Button(self.root, text="Grayscale", command=self.apply_grayscale)
        self.grayscale_btn.pack(side=tk.LEFT, padx=5)
        self.sepia_btn = tk.Button(self.root, text="Sepia", command=self.apply_sepia)
        self.sepia_btn.pack(side=tk.LEFT, padx=5)
        self.invert_btn = tk.Button(self.root, text="Invert", command=self.apply_invert)
        self.invert_btn.pack(side=tk.LEFT, padx=5)

# Save Button
        self.save_btn = tk.Button(self.root, text="Save Image", command=self.save)
        self.save_btn.pack(pady=10)


    def save(self):
        if not self.modified_image:
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")])
        if file_path:
            self.modified_image.save(file_path)
            
    def upload(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
        if file_path:
            self.image = Image.open(file_path)
            self.modified_image = self.image.copy()
            self.display_image(self.modified_image)

    def display_image(self,img):
        max_size = (400,400)
        img = img.copy()
        img.thumbnail(max_size)
        self.photo = ImageTk.PhotoImage(img)
        self.image_label.config(image=self.photo)
        self.image_label.image = self.photo

    def update(self,event=None):
        if self.image:
            img_array = np.array(self.image).astype(np.float32)

            brightness = self.brightness_slider.get()
            contrast = self.contrast_slider.get()

            img_array = img_array * contrast + brightness
            img_array = np.clip(img_array, 0, 255).astype(np.uint8)

            self.modified_image = Image.fromarray(img_array)
            self.display_image(self.modified_image)

    def apply_grayscale(self):
        if self.image:
            img_array = np.array(self.image)
            gray = np.mean(img_array,axis=2).astype(np.uint8)
            gray_img = np.stack((gray,)*3,axis=-1)
            self.modified_image = Image.fromarray(gray_img)
            self.display_image(self.modified_image)

    def apply_invert(self):
        if self.image:
            img_array = 255 - np.array(self.image)
            self.modified_image= Image.fromarray(img_array)
            self.display_image(self.modified_image)

    def apply_sepia(self):
        if self.image:
         img_array = np.array(self.image).astype(np.float32)
         sepia_filter = np.array([[0.393, 0.769, 0.189],
                                 [0.349, 0.686, 0.168],
                                 [0.272, 0.534, 0.131]])
         sepia = img_array @ sepia_filter.T
         sepia = np.clip(sepia, 0, 255).astype(np.uint8)
         self.modified_image = Image.fromarray(sepia)
         self.display_image(self.modified_image)

root = tk.Tk()
app = Image_Editor(root)
root.mainloop()