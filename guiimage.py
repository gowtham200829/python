from tkinter import*
from PIL import Image,ImageTk

root=Tk()
root.geometry("400x400")
root.title("carimage")

bgimage=Image.open("car.jpeg")
bgphoto=ImageTk.PhotoImage(bgimage.resize((500,500)))

l1=Label(root,image=bgphoto)
l1.place(x=0,y=0,relwidth=1,relheight=1)

f=Frame(root,bg="silver",padx=20,pady=20)
f.place(relx=0.5,rely=0.5,anchor="center")



e1=Entry(f)
e1.grid(row=0,column=1)

e2=Entry(f)
e2.grid(row=1,column=1)

def submit():
    print(f"name:",e1.get()+"\nage:",e2.get())

b=Button(f,text="submit",command=submit)
b.grid(row=4,column=1)

root. mainloop()