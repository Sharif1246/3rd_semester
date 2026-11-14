import tkinter as tk

root = tk.Tk()
root.title("MY GUI")
root.geometry("400x300")
root.minsize(300, 200)

label = tk.Label(root, text="Hello Everyone!", font=("Arial", 16))
label.pack()

name_entry = tk.Entry(root)
name_entry.pack()

def save():
    n = name_entry.get()
    print(f" name : {n} ")
save_button = tk.Button(root, text="save", command= save)
save_button.pack()

def clear():
    name_entry.delete(0, tk.END)
clear_button = tk.Button(root, text="clear", command=clear)
clear_button.pack()

root.mainloop()


