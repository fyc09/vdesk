import tkinter as tk
import multiprocessing

class A:
    def __init__(self):
        self.app = tk.Tk()
        self.app.attributes("-topmost", True)
        self.app.geometry("300x100+0+0")
        self.app.overrideredirect(True)
        self.gesture_label = tk.Label(self.app, text="PALM_UP")
        self.gesture_label.pack()
        multiprocessing.Process(target=self.app.mainloop).start()

a = A()
