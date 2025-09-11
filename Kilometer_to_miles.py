import tkinter as tk
from tkinter import ttk
# import ttkbootstrap as ttk

def convert():
    try:
        kilometers_input = entry_int_km
        miles_output = kilometers_input.get() * 0.621371
        output_string.set(miles_output)
    except ValueError:
        output_label.config(text="Entrée invalide")

# window
window = tk.Tk()
window.title("Convertir les kilomètres en miles")
window.geometry("300x150")

# title
title_label = ttk.Label(window, text='Kilomètres en miles', font='Calibri 24 bold')
title_label.pack()

# input field
input_frame = ttk.Frame(window)
entry_int_km = tk.IntVar()
entry_km = ttk.Entry(input_frame, textvariable=entry_int_km)
button = ttk.Button(input_frame, text = "Convertir", command= convert)
entry_km.pack(side="left", padx=10)
button.pack(side="left")
input_frame.pack(pady=10)

#output field
output_string = tk.StringVar()
output_label = ttk.Label(window, text='Ouput', font='Calibri 24', textvariable= output_string)
output_label.pack(pady=5)

# loop
window.mainloop()