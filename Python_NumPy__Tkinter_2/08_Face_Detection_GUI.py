import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2

class FaceDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Detection GUI")
        self.root.geometry("800x600")

        self.label = tk.Label(root, text="Face Detection using OpenCV", font=("Arial", 18, "bold"))
        self.label.pack(pady=10)

        self.btn_load = tk.Button(root, text="Load Image", command=self.load_image)
        self.btn_load.pack(pady=5)

        self.canvas = tk.Label(root)
        self.canvas.pack()

        # Load pre-trained Haar Cascade
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png *.jpeg")])
        if not path:
            return

        # Read image using OpenCV
        image = cv2.imread(path)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)

        # Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # Convert to RGB for PIL
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image_pil = Image.fromarray(image_rgb)
        image_tk = ImageTk.PhotoImage(image_pil)

        # Show on canvas
        self.canvas.configure(image=image_tk)
        self.canvas.image = image_tk

# Create GUI window
root = tk.Tk()
app = FaceDetectorApp(root)
root.mainloop()
