from tkinter import*
from tkinter import ttk

root=Tk()
root.title("combobox")
root.geometry("400x400")

f1=Frame(root,width="300",height="200",background="skyblue")
f1.place(relx=0.5,rely=0.5,anchor="center")

l1=Label(f1,text=" select state",bg="skyblue",fg="black")
l1.pack(padx=10,pady=10)

state=[" ","tamilnadu","karnataka","Andhra"]
c1=ttk.Combobox(f1,values=state)
c1.pack(padx=10,pady=10)

c1.set(state[0])

def submit():
    print("selcet select is:",c1.get())

b1=Button(f1,text="submit",command=submit,bg="red",fg="black")
b1.pack(padx=10,pady=10)

root.mainloop()