'''fruits=["apple","orange","banana",]
print(fruits)

fruits.append("dragon fruits")
print(fruits)

fruits.append("green apple")
print(fruits)

fruits.remove("dragon fruits")
print(fruits)

fruits.insert(3,"red apple")
print(fruits)

fruits.pop()
print(fruits)

fruits.pop(2)
print(fruits)

a=fruits.copy()
print(a)

b=fruits.count("apple")
print(b)
fruits.reverse()
print(fruits)

print(len(fruits))


print(fruits[0:-1])

fruits.clear()
print(fruits)

a=[1,2,3,4,5,6]
print(max(a))
print(sum(a))
b=[1,4,5,7]
a.extend(b)
print(a)


a=[]
for i in range(2):
    n=input("enter the name:")
    m=int(input("enter the age:"))
    b=[n,m]
    a.append(b)
    if(m>18):
        b.remove(n)
        
print(a)'''



a=[]
for i in range(2):
    m=input("enter the name:")
    n=int(input("enter the age:"))
    o=int(input("enter the number:"))
    b=[m,n,o]
    a.append(b)
    if(n>18):
        b.remove(m)
        b.remove(o)
print(a)   
        














    

