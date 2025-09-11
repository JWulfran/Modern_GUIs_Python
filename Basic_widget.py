import tkinter as tk
from tkinter import ttk

# Fontion
def button_func():
    print("Hello world!")

# Fenêtre
window = tk.Tk()
window.title('Window and widgets')
window.geometry('600x250')

# Étiquette
label = ttk.Label(master=window, text='This is a test')
label.pack()

# Texte
text = tk.Text(master=window, height=10, width=60)
text.pack()

# Entrée
entry = ttk.Entry(master=window)
entry.pack()

# Button
button = ttk.Button(master=window, text= 'A button', command=button_func)
button.pack()


# La boucle qui fait tourner le programme
window.mainloop()
    