'''a=[]
for i in range(4):
    m=input("enter the name:")
    n=int(input("enter the age:"))
    o=int(input("enter the mobile.no:"))
    b=[m,n,o]
    a.append(b)
    if n>18:
        b.remove(m)
        b.remove(o)
print(a)        
        
    
s={"raju","bheem","chukki","kalliya","tuntun aunty","tuntun aunty"}
print(s)
print("bheem" in s)
print("tuntun aunty" not in s)


a=set("tuntun aunty")
print(a)


s=set("shinchan")
r=set("himawari")
print("s-r",s-r)
dic={}
dic.setdefault("naruto","hinata")
dic.setdefault("sasuke","sakura")
dic.setdefault("shikamaru","gara")
dic.setdefault("giraya","minato")
print(dic)



a={"name":"gowtham","age":20,"place":"akkur"}
print(list(a))
dic.update(a)


a=input("enter the password:")
assert a=="nira"
try:
    print(a)
except ValueError:
    print("it is not password")
else:
    print("gowtham")
finally:
    print("program vanthuruch'''

