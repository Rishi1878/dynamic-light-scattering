# visualize.py

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from analyze import calculate_wave_vector, beta_average_data_points, beta_polyfit, calculate_mono_exponential_fit, method_of_cumulants_fit

class DLSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DLS Analysis Tool")
        self.geometry("900x850")
        self.configure(background="#f0f0f0")
        self.create_widgets()
        self.tau_data = None
        self.g2_data = None
        self.beta = 1.0

    def create_widgets(self):
        # Create GUI elements: import button, parameter inputs, buttons for plotting & analysis
        # Example:
        control_frame = ttk.Frame(self, padding=10)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)

        import_button = ttk.Button(control_frame, text="Import Excel File", command=self.import_file)
        import_button.pack(fill=tk.X)

        # More widgets input for parameters, beta calculation, plotting etc.

        self.figure, self.ax = plt.subplots()
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

    def import_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
        if file_path:
            df = pd.read_excel(file_path)
            # Assume tau_data first columns except last, g2_data last column
            self.tau_data = df.iloc[1:, :-1].values.flatten()
            self.g2_data = df.iloc[1:, -1].values.flatten()
            messagebox.showinfo("Data Imported", f"Data loaded: {len(self.tau_data)} points")

    def plot_raw_data(self):
        if self.tau_data is None or self.g2_data is None:
            messagebox.showerror("Error", "No data imported")
            return
        self.ax.clear()
        self.ax.scatter(self.tau_data, self.g2_data, color='green', label='Raw Data')
        self.ax.set_xscale('log')
        self.ax.set_xlabel('Tau')
        self.ax.set_ylabel('g2(tau)')
        self.ax.legend()
        self.figure.tight_layout()
        self.canvas.draw()

    # Other UI actions calling analyze.py functions

if __name__ == "__main__":
    app = DLSApp()
    app.mainloop()
