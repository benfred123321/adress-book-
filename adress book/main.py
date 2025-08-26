from tkinter import *

window = Tk()
window.geometry("500x500")
window.configure(bg = "light green")

lable1 = Label(window,text= "my adress book",bg = "light green")
lable1.pack(side = TOP)

button1 = Button(window,text= "open")
button1.pack(side = TOP)

Frame1 = Frame(window,bg= "blue")
Frame1.pack(side  = RIGHT,fill = BOTH)

lable2 = Label(window,text= "name",bg = "light green")
lable2.place(x=0,y=100)

lable3 = Label(window,text= " adress",bg = "light green")
lable3.place(x=0,y=150)

lable4 = Label(window,text= "mobile",bg = "light green")
lable4.place(x=0,y=200)

lable5 = Label(window,text= "email",bg = "light green")
lable5.place(x=0,y=250)

lable6 = Label(window,text= "birthday",bg = "light green")
lable6.place(x=0,y=300)

entry1=Entry(window,font = ("Arial"),fg = "black",bg="violet")
entry1.place(x = 100,y=100)

entry2=Entry(window,font = ("Arial"),fg = "black",bg="violet")
entry2.place(x = 100,y=150)

entry3=Entry(window,font = ("Arial"),fg = "black",bg="violet")
entry3.place(x = 100,y=200)

entry4=Entry(window,font = ("Arial"),fg = "black",bg="violet")
entry4.place(x = 100,y=250)

entry5=Entry(window,font = ("Arial"),fg = "black",bg="violet")
entry5.place(x = 100,y=300)



window.mainloop()