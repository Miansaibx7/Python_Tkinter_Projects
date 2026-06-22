import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Functions:
    def avg(self, data): return np.mean(data)
    def highest(self, data): return np.max(data)
    def lowest(self, data): return np.min(data)

root = tk.Tk()

class Weather:
    def __init__(self, root):
        self.root = root
        self.root.title('Weather Data Analyzer')
        self.root.geometry("500x600")
        self.load_data = None

        self.label_data = tk.Label(root, text="Upload the File", font=('Arial', 12))
        self.label_data.pack(pady=10)

        self.btn_data = tk.Button(root, text="Load File", font=("Ink Free", 12), width=10, height=1, command=self.load_file)
        self.btn_data.pack(pady=5)

        self.label_result = tk.Label(root, text="", font=('Arial', 12), justify="left")
        self.label_result.pack(pady=10)

        self.plot_btn = tk.Button(root, text="Show Plot", font=("Ink Free", 12), command=self.plot_data, state='disabled')
        self.plot_btn.pack(pady=10)

    def load_file(self):
        file = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=[("CSV Files", "*.csv")]
        )
        if file:
            try:
                self.load_data = np.genfromtxt(file, delimiter=',', skip_header=1)

                if self.load_data.ndim == 1:
                    self.load_data = self.load_data.reshape(-1, len(self.load_data))

                # Extract min and max temperature
                min_temp = self.load_data[:, 1]
                max_temp = self.load_data[:, 2]
                avg_temp = (min_temp + max_temp) / 2

                fn = Functions()
                avg = fn.avg(avg_temp)
                high = fn.highest(max_temp)
                low = fn.lowest(min_temp)

                result = f"📊 Weather Summary:\n\n" \
                         f"✅ Average Temperature: {avg:.2f} °C\n" \
                         f"🔥 Maximum Temperature: {high:.2f} °C\n" \
                         f"❄️ Minimum Temperature: {low:.2f} °C"

                self.label_result.config(text=result)
                self.avg_temp = avg_temp  # Save for plot
                self.plot_btn.config(state='normal')  # Enable plot button

            except Exception as e:
                self.label_result.config(text="Error loading file")
                print("Error:", e)

    def plot_data(self):
        if self.load_data is not None:
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.plot(self.avg_temp, marker='o', linestyle='-', color='blue')
            ax.set_title("Average Temperature Trend")
            ax.set_xlabel("Days")
            ax.set_ylabel("Temperature (°C)")
            ax.grid(True)

            canvas = FigureCanvasTkAgg(fig, master=self.root)
            canvas.draw()
            canvas.get_tk_widget().pack(pady=10)
        else:
            self.label_result.config(text="No data to plot")

# Run the app
app = Weather(root)
root.mainloop()
