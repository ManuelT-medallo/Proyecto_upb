from tkinter import *
from tkinter import ttk
from login import Login
from login import Registro
from container import Container
import sys 
import os

class Manager(Tk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Cronen V1.0")
        self.geometry("1100x650+120+20")
        self.resizable(False, False)

        container = Frame(self)
        container.pack(side=TOP, fill=BOTH, expand=True)
        container.configure(bg="#BF4F3B")

        self.frames = {}
        for i in (Login, Registro, Container):
            frame = i(container, self)
            self.frames[i] = frame
            frame.place(x=0, y=0, width=1100, height=650)

        self.show_frame(Container)

        self.style = ttk.Style() 
        self.style.theme_use("clam")

    def show_frame(self, container):
        frame = self.frames[container]
        print(f"Mostrando: {container}")  
        frame.tkraise()

    def main():
        app = Manager()
        app.mainloop()




