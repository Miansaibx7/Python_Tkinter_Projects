import tkinter as tk
from tkinter import filedialog, messagebox
import numpy as np
import csv

class MedicalAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Data Analyzer")
        self.root.geometry("600x500")
        self.data = []

        # GUI Elements
        self.load_btn = tk.Button(root, text="Load CSV", command=self.load_csv)
        self.load_btn.pack(pady=10)

        self.listbox = tk.Listbox(root, width=50)
        self.listbox.pack(pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.analyze_patient)

        self.result_text = tk.Text(root, height=10, width=60)
        self.result_text.pack(pady=10)

        self.stats_btn = tk.Button(root, text="Show Statistics", command=self.show_statistics)
        self.stats_btn.pack(pady=10)

    def load_csv(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if not file_path:
            return

        with open(file_path, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            self.data = [row for row in reader]
            self.listbox.delete(0, tk.END)
            for i, row in enumerate(self.data):
                self.listbox.insert(tk.END, f"{i+1}. {row['Name']}")

    def analyze_patient(self, event):
        if not self.data:
            return
        index = self.listbox.curselection()
        if not index:
            return
        patient = self.data[index[0]]

        try:
            height_m = float(patient['Height(cm)']) / 100
            weight = float(patient['Weight(kg)'])
            age = float(patient['Age'])
            bp = float(patient['BloodPressure'])

            bmi = weight / (height_m ** 2)
            risk_score = self.calculate_risk(age, bmi, bp)

            output = (
                f"Name: {patient['Name']}\n"
                f"Age: {age}\n"
                f"Height: {height_m:.2f} m\n"
                f"Weight: {weight} kg\n"
                f"BMI: {bmi:.2f}\n"
                f"Blood Pressure: {bp} mmHg\n"
                f"Risk Score: {risk_score:.2f}/10"
            )
        except Exception as e:
            output = f"Error analyzing data: {str(e)}"

        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, output)

    def calculate_risk(self, age, bmi, bp):
        # Simple formula for demo
        return min(10, (age/10 + bmi/10 + bp/20))

    def show_statistics(self):
        if not self.data:
            messagebox.showinfo("No Data", "Please load patient data first.")
            return

        ages = np.array([float(p['Age']) for p in self.data])
        heights = np.array([float(p['Height(cm)']) for p in self.data]) / 100
        weights = np.array([float(p['Weight(kg)']) for p in self.data])
        bmis = weights / (heights ** 2)

        output = (
            f"Total Patients: {len(self.data)}\n"
            f"Average Age: {np.mean(ages):.2f}\n"
            f"Max BMI: {np.max(bmis):.2f}\n"
            f"Min BMI: {np.min(bmis):.2f}\n"
            f"Average BMI: {np.mean(bmis):.2f}"
        )

        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, output)

# Main App Run
if __name__ == "__main__":
    root = tk.Tk()
    app = MedicalAnalyzer(root)
    root.mainloop()
