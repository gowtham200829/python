from tkinter import*
from PIL import Image,ImageTk
from tkinter import messagebox
root=Tk()
root.title("application")
root.geometry("500x500")

bgimage=Image.open("iron.jpg")
bgphoto=ImageTk.PhotoImage(bgimage.resize((500,500)))

l1=Label(root,image=bgphoto)
l1.place(x=0,y=0,relheight=1,relwidth=1)

f=Frame(root,width=300,height=200,background="white")
f.place(relx=0.5,rely=0.5,anchor="center")

f1=Frame(root,width=250,height=160,background="black")
f1.place(relx=0.5,rely=0.5,anchor="center")

l2=Label(f,text="bank application",fg="black",bg="magenta")
l2.place(x=100,y=1)
def bank():
    r=Tk()
    r.geometry("300x300")

    f2=Frame(r,width=400,height=400,bg="silver")
    f2.pack()

    l3=Label(r,text="user name:",fg="white",bg="black")
    l3.place(x=10,y=1)

    e1=Entry(r)
    e1.place(x=80,y=1)

    l4=Label(r,text="password:",fg="white",bg="black")
    l4.place(x=10,y=30)

    e2=Entry(r)
    e2.place(x=80,y=30)
    def submit():
        a=e1.get()
        b=e2.get()
        if a=="gowtham" and b=="pass123":
            messagebox.showinfo("verified","login")
        else:    
            messagebox.showerror("error","your login failed")

            
    b2=Button(r,text="submit",command=submit)
    b2.place(x=110,y=70)    


b1=Button(f1,text="ADMIN",command=bank,fg="black",bg="silver")
b1.place(x=30,y=70)




root.mainloop()
    




































