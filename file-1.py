import tkinter as tk

root = tk.Tk()
root.geometry("400x400")
root.title("Frame")

frame = tk.Frame(root,bg="lightblue",width = 300, height = 200)
frame.pack(pady=50)


label1 = tk.Label(frame, text = "This is a Frame Label", bg = "lightgreen", font = ("Arial", 16))
label1.pack(pady = 20)

root.mainloop()