import tkinter as tk 
from tkinter import ttk

def button_func():
    print(entry.get())

window = tk.Tk()
window.title("Getting and setting widget data")

label = ttk.Label(master=window, text='Some text')
label.pack()

entry = ttk.Entry(master=window)
entry.pack()

button = ttk.Button(master=window, text = 'The button', command= button_func)
button.pack()

window.mainloop()