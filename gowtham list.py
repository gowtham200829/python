a=[]
for i in range(2):
    b=input("enter the name:")
    c=int(input("enter the age:"))
    d=input("enter the place:")
    g=[b,c,d]
    a.append(g)
    if c>20:
        g.remove(b)
        g.remove(d)
print(a)
        

