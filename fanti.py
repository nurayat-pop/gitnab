from tkinter import *
from tkinter import ttk
from tkinter import messagebox

CORRECT_PASS = "2314"

def check_pass():
    user_pass = entry.get()
    if user_pass == CORRECT_PASS:
        messagebox.showinfo("NICE","NICE NICE")
    else:
        messagebox.showerror("ERROR","WRONG PASSWORD")

root = Tk()
root.title("Enter Password")
root.geometry("300x300")

entry = ttk.Entry(root, show="●", font=("Arial", 20), width=5)
entry.place(x=70, y=30)

btn1 = ttk.Button(root, text="1", command=lambda: entry.insert(END, "1"))
btn1.place(x=50, y=100)

btn2 = ttk.Button(root, text="2", command=lambda: entry.insert(END, "2"))
btn2.place(x=120, y=140)

btn3 = ttk.Button(root, text="3", command=lambda: entry.insert(END, "3"))
btn3.place(x=200, y=90)

btn4 = ttk.Button(root, text="4", command=lambda: entry.insert(END, "4"))
btn4.place(x=80, y=200)

check_btn = ttk.Button(root, text="OK", command=check_pass)
check_btn.place(x=130, y=250)

root.mainloop()