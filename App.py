from tkinter import *
from time import *
def update():
    time_string = strftime("%H:%M:%S %p")
    time_label.config(text=time_string)
     

    day_string = strftime("%A")
    day_label.config(text=day_string)

    date_string = strftime("%B %d, %Y")
    date_label.config(text=date_string)



    Window.after(1000,update)


Window = Tk()

time_label = Label(Window, font=("Ariel", 50),fg="#00FF00", bg="black")
time_label.pack()

day_label = Label(Window, font=("Ink free", 50))
day_label.pack()


date_label = Label(Window, font=("Ink free", 50))
date_label.pack()



update()

Window.mainloop()
