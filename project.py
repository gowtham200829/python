from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk
root=Tk()
root.geometry("500x500")
root.title("login page")

bg_image=Image.open("iron.jpg")
bg_photo=ImageTk.PhotoImage(bg_image.resize((500,500)))

l1=Label(root,image=bg_photo)
l1.place(relx=0.5,rely=0.5,anchor="center")

f1=Frame(root,width=300,height=300,background="black")
f1.place(relx=0.5,rely=0.5,anchor="center")

l2=Label(f1,text="username")
l2.place(x=110,y=20)

e1=Entry(f1)
e1.place(x=80,y=60)

l3=Label(f1,text="password")
l3.place(x=110,y=100)

e2=Entry(f1)
e2.place(x=80,y=140)

def submit():
    if e1.get()=="gowtham" and e2.get()=="pass123":
        a=Tk()
        a.geometry("500x500")
        a.title("register form")
        f2=Frame(a,width=10,height=10,background="gray")
        f2.place(x=0,y=0,relheight=1,relwidth=1)
        f3=Frame(a,width=500,height=500,background="skyblue")
        f3.place(relx=0.5,rely=0.5,anchor="center")
        l4=Label(f3,text="register form",bg="skyblue",fg="black",font=("Old English Text MT",25,"bold"))
        l4.place(x=170,y=1)
        l5=Label(f3,text="name:",bg="skyblue",fg="black",font=("Bradley Hand ITC",15,"bold"))
        l5.place(x=10,y=60)
        l6=Label(f3,text="age:",bg="skyblue",fg="black",font=("Bradley Hand ITC",15,"bold"))
        l6.place(x=10,y=90)
        l7=Label(f3,text="email:",bg="skyblue",fg="black",font=("Bradley Hand ITC",13,"bold"))
        l7.place(x=10,y=120)
        l8=Label(f3,text="address:",bg="skyblue",fg="black",font=("Bradley Hand ITC",13,"bold"))  
        l8.place(x=10,y=150) 
        l9=Label(f3,text="gender:",bg="skyblue",fg="black",font=("Bradley Hand ITC",13,"bold"))     
        l9.place(x=10,y=180)
        l10=Label(f3,text="course:",bg="skyblue",fg="black",font=("Bradley Hand ITC",13,"bold"))
        l10.place(x=10,y=210)
        l11=Label(f3,text="country:",bg="skyblue",fg="black",font=("Bradley Hand ITC",13,"bold"))
        l11.place(x=10,y=320)
        
        
        e3=Entry(f3)
        e3.place(x=90,y=65)
        e4=Entry(f3)
        e4.place(x=90,y=95)
        e5=Entry(f3)
        e5.place(x=90,y=120)
        e6=Entry(f3)
        e6.place(x=90,y=150)
        a=IntVar()
        r1=Radiobutton(f3,text="male",variable=a,value=1)
        r1.place(x=90,y=180)
        r2=Radiobutton(f3,text="female",variable=a,value=2)
        r2.place(x=150,y=180)
        a1=IntVar()
        c1=Checkbutton(f3,text="python",variable=a1)
        c1.place(x=90,y=210)
        a2=IntVar()
        c2=Checkbutton(f3,text="java",variable=a2)
        c2.place(x=90,y=250)
        a3=IntVar()
        c3=Checkbutton(f3,text="c++",variable=a3)
        c3.place(x=90,y=290)
        option=["","india","america","pakistan"]
        i=ttk.Combobox(f3,values=option)
        i.place(x=90,y=325)


        def gowtham():
            p=e3.get()
            b=e4.get()
            c=e5.get()
            d=e6.get()
            

            
            
            file=open("file.txt","a")
            file.write("name:"+p+"\n")
            file.write("age:"+b+"\n")
            file.write("email:"+c+"\n")
            file.write("address:"+d+"\n")
            file.write("gender:"+str(a.get())+"\n")
            file.write("course:"+str(a1.get())+"\n")
            file.write("course:"+str(a2.get())+"\n")
            file.write("country:"+str(i))
            
    b2=Button(f3,text="submit",command=gowtham)
    b2.place(x=200,y=370)


b1=Button(f1,text="login",command=submit)
b1.place(x=120,y=180)        

root.mainloop()