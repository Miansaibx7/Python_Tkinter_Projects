import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import numpy as np

root = ttk.Window(themename="cosmo")  # You can change theme if you want
root.title("BMI Calculator")
root.geometry("400x600")

class BMI:
    def __init__(self, root):
        self.root = root
        self.list_BMI = []

        # Title Label
        self.title_label = ttk.Label(root, text="BMI Calculator", font=("Arial", 18, "bold"))
        self.title_label.pack(pady=(20, 10))

        # Name
        self.label_name = ttk.Label(root, text="Enter Your Name:", font=("Arial", 12))
        self.label_name.pack(padx=10, pady=(10, 5))
        self.entry_name = ttk.Entry(root, font=("Arial", 12))
        self.entry_name.pack(fill="x", padx=20, pady=5, ipady=6)

        # Age
        self.label_age = ttk.Label(root, text="Enter Your Age:", font=("Arial", 12))
        self.label_age.pack(padx=10, pady=(10, 5))
        self.entry_age = ttk.Entry(root, font=("Arial", 12))
        self.entry_age.pack(fill="x", padx=20, pady=5, ipady=6)

        # Height
        self.label_height = ttk.Label(root, text="Enter Your Height (m):", font=("Arial", 12))
        self.label_height.pack(padx=10, pady=(10, 5))
        self.entry_height = ttk.Entry(root, font=("Arial", 12))
        self.entry_height.pack(fill="x", padx=20, pady=5, ipady=6)

        # Weight
        self.label_weight = ttk.Label(root, text="Enter Your Weight (kg):", font=("Arial", 12))
        self.label_weight.pack(padx=10, pady=(10, 5))
        self.entry_weight = ttk.Entry(root, font=("Arial", 12))
        self.entry_weight.pack(fill="x", padx=20, pady=5, ipady=6)

        # Calculate Button
        self.calc_button = ttk.Button(root, text="Calculate BMI", bootstyle=PRIMARY, command=self.Calculate_BMI)
        self.calc_button.pack(pady=20, ipadx=10, ipady=6)

        # Output Label
        self.output_label = ttk.Label(root, text="", font=("Arial", 12), justify="left", anchor="w", wraplength=350)
        self.output_label.pack(fill="both", padx=20, pady=10, expand=True)

    def Calculate_BMI(self):
        try:
            name = self.entry_name.get()
            height = float(self.entry_height.get())
            weight = float(self.entry_weight.get())
            bmi = weight / (height ** 2)
            self.list_BMI.append(bmi)

            # Determine BMI Category
            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal weight"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obese"

            # Statistics
            arr = np.array(self.list_BMI)
            result = (
                f"{name}, your BMI is: {bmi:.2f}\n"
                f"Category: {category}\n\n"
                f"Average BMI: {np.mean(arr):.2f}\n"
                f"Highest BMI: {np.max(arr):.2f}\n"
                f"Lowest BMI: {np.min(arr):.2f}\n"
            )

            self.output_label.config(text=result)
        except ValueError:
            self.output_label.config(text="Please enter valid numeric values for height and weight.")

# Create App
app = BMI(root)
root.mainloop()
