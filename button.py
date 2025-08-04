'''''from tkinter import *
root=Tk()
root.geometry("500x400")

b1=Button(root,text="Save")
b1.pack()

b2=Button(root,text="Submit")
b2.pack()

b3=Button(root,text="Reset")
b3.pack()

b4=Button(root,text="diamond claim")
b4.pack()

root.mainloop()
from tkinter import *
root=Tk()
root.geometry("500x400")
a=Button(root,text="gold claim")
a.grid(row=0,column=0)
root.mainloop()

from tkinter import *
root=Tk()
root.geometry("500x400")

l1=Label(root,text="Name")
l1.pack()

e1=Entry(root)
e1.pack()

l2=Label(root,text="age")
l2.pack()

e2=Entry(root)
e2.pack()

root.mainloop()

from tkinter import *
root=Tk()
root.geometry("500x400")
l1=Label(root,text="Name")
l1.grid(row=0,column=0)
e1=Entry(root)
e1.grid(row=1,column=0)
root.mainloop()

from tkinter import *
root=Tk()
root.geometry("300x300")
a=Label(root,text="gowtham")
a.place(x=110,y=5)
b=Frame(root,width=110,height=50,background="black")
b.place(x=90,y=30)
c=Label(b,text="nira",background="white",foreground="green",font=("Bradley Hand ITC",20,"bold"))
c.place(x=30,y=5)
d=Entry(root)
d.place(x=60,y=90)
e=Button(root,text="claim x")
e.place(x=120,y=120)

root.mainloop()

from tkinter import*
root=Tk()
root.geometry("500x400")
root.title("dragon ball")

e1=Entry(root)
e1.pack()

e2=Entry(root)
e2.pack()

e3=Entry(root)
e3.pack()


def submit():
    a=int(e1.get())+int(e2.get())
    e3.delete(0,a)
    e3.insert(0,a)

b=Button(root,text="submit",command=submit) 
b.pack()

root.mainloop()'''

from tkinter import *
root = Tk()
root.geometry("300x300")
root.title("Dragon Ball")

a1=Label(root,text="enisial")
a1.pack()
a=Entry(root)
a.pack()

b1=Label(root,text="point")
b1.pack()
b=Entry(root)
b.pack()

c1=Label(root,text="name")
c1.pack()
c=Entry(root)
c.pack()

d1=Label(root,text="full name")
d1.pack()
d=Entry(root)
d.pack()


def claim():
    x=a.get()
    y=b.get()
    z=c.get()
    d.insert(0,x+y+z)
b1=Button(root,text="claim",command=claim)
b1.pack()
root.mainloop()    