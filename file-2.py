import tkinter as tk
root = tk.Tk()
root.geometry("450x420")
root.title("login app")

frame1 = tk.Frame(root, bg="white", height = 250)
frame1.pack(fill = "x")

l1 = tk.Label(frame1, text="full name", bg="lightblue", fg="white", width= 12)
l1.place(x = 20, y = 20)

e1 = tk.Entry(frame1)
e1.place(x = 150, y = 20)

l2 = tk.Label(frame1, text="email-id", bg="lightblue", fg="white", width= 12)
l2.place(x = 20, y = 80)

e2 = tk.Entry(frame1)
e2.place(x = 150, y = 80)

l3 = tk.Label(frame1, text="Password", bg="lightblue", fg="white", width= 12)
l3.place(x = 20, y = 140)

e3 = tk.Entry(frame1)
e3.place(x = 150, y = 140)

button1 = tk.Button(frame1, text= "create account", bg = "red")
button1.place(x = 130, y = 210)

root.mainloop()
