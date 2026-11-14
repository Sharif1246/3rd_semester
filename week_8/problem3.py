import tkinter as tk

root = tk.Tk()
root.title("Image Profile Card")
root.geometry("450x500")
root.resizable(False, False)

profile_frame = tk.Frame(root, padx=25, pady=25, bd=2, relief="groove")
profile_frame.pack(pady=30)

photo = tk.PhotoImage(file=r"C:\Users\ALI\OneDrive\Desktop\testing\3rdsemster\week_8\profile.png")
photo = photo.subsample(3, 3)

image_label = tk.Label(profile_frame, image=photo)
image_label.pack(pady=10)

name_label = tk.Label(profile_frame, text="Sharif Ahmad", font=("Arial", 18, "bold"))
name_label.pack(pady=5)

department_label = tk.Label(profile_frame, text="Department: Computer Science", font=("Arial", 12))
department_label.pack(pady=5)

email_label = tk.Label(profile_frame, text="Email: sharif@example.com", font=("Arial", 11))
email_label.pack(pady=5)

button_frame = tk.Frame(profile_frame)
button_frame.pack(pady=20)

edit_button = tk.Button(button_frame, text="Edit", font=("Arial", 11), width=10)
edit_button.pack(side="left", padx=10)

close_button = tk.Button(button_frame, text="Close", font=("Arial", 11), width=10, command=root.destroy)
close_button.pack(side="left", padx=10)

root.mainloop()