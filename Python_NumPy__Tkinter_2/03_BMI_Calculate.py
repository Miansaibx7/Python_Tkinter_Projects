import tkinter as tk
import numpy as np

root = tk.Tk()

class BMI:
    def __init__(self, root):
        self.root = root
        self.root.title("BMI Calculator")
        self.root.geometry("400x600")
        self.root.configure(bg="#f0f0f0")

        self.list_BMI = []

        # Name
        self.label_name = tk.Label(root, text="Enter Your Name", font=("Arial", 12), bg="#f0f0f0")
        self.label_name.pack(padx=10, pady=(20, 5))
        self.entry_name = tk.Entry(root, font=("Ink Free", 12), relief="ridge", borderwidth=4)
        self.entry_name.pack(fill="both", ipadx=5, ipady=7, padx=20, pady=5)

        # Age
        self.label_age = tk.Label(root, text="Enter Your Age", font=("Arial", 12), bg="#f0f0f0")
        self.label_age.pack(padx=10, pady=5)
        self.entry_age = tk.Entry(root, font=("Ink Free", 12), relief="ridge", borderwidth=4)
        self.entry_age.pack(fill="both", ipadx=5, ipady=7, padx=20, pady=5)

        # Height
        self.label_height = tk.Label(root, text="Enter Your Height (m)", font=("Arial", 12), bg="#f0f0f0")
        self.label_height.pack(padx=10, pady=5)
        self.entry_height = tk.Entry(root, font=("Ink Free", 12), relief="ridge", borderwidth=4)
        self.entry_height.pack(fill="both", ipadx=5, ipady=7, padx=20, pady=5)

        # Weight
        self.label_weight = tk.Label(root, text="Enter Your Weight (kg)", font=("Arial", 12), bg="#f0f0f0")
        self.label_weight.pack(padx=10, pady=5)
        self.entry_weight = tk.Entry(root, font=("Ink Free", 12), relief="ridge", borderwidth=4)
        self.entry_weight.pack(fill="both", ipadx=5, ipady=7, padx=20, pady=5)

        # Button
        self.button = tk.Button(root, text="Calculate BMI", font=('Arial', 12, 'bold'), fg="#ffffff", bg="#007acc", command=self.Calculate_BMI)
        self.button.pack(pady=20, ipadx=10, ipady=5)

        # Output Label
        self.output_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0", justify="left", fg="#000000", anchor="w")
        self.output_label.pack(fill="both", padx=20, pady=10)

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

# Functions class (for future advanced work)
class Functions:
    def avg(self, data): return np.mean(data)
    def std(self, data): return np.std(data)
    def highest(self, data): return np.max(data)
    def lowest(self, data): return np.min(data)

app = BMI(root)
root.mainloop()
