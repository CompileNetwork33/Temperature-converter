import tkinter as tk
import numpy as np
 # Function to convert Celsius to Fahrenheit
def c_to_f():
    try:
        c = float(entry.get())
        c_array = np.array([c])
        f = c_array * 9/5 + 32
        result_label.config(text=f"Fahrenheit: {f[0]:.2f}°F")
    except:
        result_label.config(text="Invalid Input!")

# Function to convert Fahrenheit to Celsius
def f_to_c():
    try:
        f = float(entry.get())
        f_array = np.array([f])
        c = (f_array - 32) * 5/9
        result_label.config(text=f"Celsius: {c[0]:.2f}°C")
    except:
        result_label.config(text="Invalid Input!")

# GUI window
win = tk.Tk()
win.title("Temperature Converter")
win.geometry("360x300")
win.config(bg="#e8f1f5")

# Title
title = tk.Label(win, text="Temperature Converter",
                 font=("Arial", 18, "bold"), bg="#e8f1f5")
title.pack(pady=10)

# Entry box
entry = tk.Entry(win, font=("Arial", 14), width=20, justify="center")
entry.pack(pady=10)

# Buttons frame
frame = tk.Frame(win, bg="#e8f1f5")
frame.pack(pady=10)

# Buttons
btn1 = tk.Button(frame, text="Celsius → Fahrenheit",
                 font=("Arial", 12), command=c_to_f, width=18)
btn1.grid(row=0, column=0, padx=5, pady=5)

btn2 = tk.Button(frame, text="Fahrenheit → Celsius",
                 font=("Arial", 12), command=f_to_c, width=18)
btn2.grid(row=0, column=1, padx=5, pady=5)

# Result label
result_label = tk.Label(win, text="Result will appear here",
                        font=("Arial", 14), bg="#e8f1f5", fg="black")
result_label.pack(pady=20)

# Run GUI loop
win.mainloop()

