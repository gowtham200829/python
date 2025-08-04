'''from tkinter import *
from tkinter import messagebox

root=Tk()
root.title("Radio")
root.geometry("300x200")

var=IntVar()
r1=Radiobutton(root,variable=var,value=1,text="Male")
r1.pack()

r2=Radiobutton(root,variable=var,value=2,text="Female")
r2.pack()

def submit():
    a=var.get()
    if a==1:
        print("Male")
    elif a==2:
        print("Female")
    else:
        messagebox.showinfo("Error message","Please select an option")

b=Button(root,text="Submit",command=submit)
b.pack()
root.mainloop()'''

'''from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("Radio")
root.geometry("300x200")

var=IntVar()
r1=Radiobutton(root,variable=var,value=1,text="men")
r1.pack()

r2=Radiobutton(root,variable=var,value=2,text="women")
r2.pack()

def entry():
    x=var.get()
    if x==1:
        print("men")
    elif x==2:
        print("women")
    else:
        messagebox.showwarning("error message","please select gender")
    
b=Button(root,text="entry",command=entry)
b.pack()
root.mainloop()'''

from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("bio form")
root.geometry("300x200")

l1=Label(root,text="name:")
l1.grid(row=0,column=0)

e1=Entry(root)
e1.grid(row=0,column=1)

l2=Label(root,text="g.mail:")
l2.grid(row=1,column=0)

e2=Entry(root)
e2.grid(row=1,column=1)

l3=Label(root,text="gender:")
l3.grid(row=2,column=0)

p=IntVar()
r1=Radiobutton(root,variable=p,value=1,text="male")
r1.grid(row=2,column=1)

r2=Radiobutton(root,variable=p,value=2,text="female")
r2.grid(row=3,column=1)

l4=Label(root,text="course:")
l4.grid(row=4,column=0)

a0=IntVar()
r3=Checkbutton(root,variable=a0,text="python")
r3.grid(row=4,column=1)

a1=IntVar()
r4=Checkbutton(root,variable=a1,text="java")
r4.grid(row=5,column=1)

a2=IntVar()
r5=Checkbutton(root,variable=a2,text="c++")
r5.grid(row=6,column=1)

a3=IntVar()
r6=Checkbutton(root,variable=a3,text="c#")
r6.grid(row=7,column=1)
def submit():
    a=e1.get()
    b=e2.get()
    print(a)
    print(b)
    x=p.get()
    if x==1:
        print("male")
    elif x==2:
        print("female")
    else:
        messagebox.showerror("error message","please select gender" )    
    g=a0.get()
    h=a1.get()
    i=a2.get()
    j=a3.get()
    print(g,h,i,j)
s=Button(root,text="submit",command=submit)
s.grid(row=8,column=1)
root.mainloop()