import tkinter

root = tkinter.Tk()
root.title("Tkinter GUI")
root.geometry("400x400")
root.configure(bg="white")
root.resizable(False, False)
root.iconbitmap("")

label = tkinter.Label(root, text="Hello World!", font=("Arial", 20), bg="white")
label.place(x=100, y=100)

root.mainloop()

