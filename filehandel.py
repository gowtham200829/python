'''file=open("file.txt","w")
file.write("i am gowtham")
file.close()

file=open("file.txt","a")
file.write("\ti am arul")
file.close()

file=open("file.txt","r")
a=file.read()
print(a)

file=open("file.txt","a")
name=input("enter your name:")
place=input("enter your place:")
file.write("\n"+name+"\t"+place)
file.close()

file=open("file.txt","r")
a=file.read()
print(a)
file=open("task","w")
file.write("tanjiro")
file.close()
file=open("task","a")
file.write("\nkamado")'''


'''file=open("file.txt","w")
file.write("i am gowtham")
file.close()

file=open("file.txt","a")
file.write("\ni am arul")
file.close()

file=open("file.txt","a")
file.write("\ti am arul")
file.close()

file=open("file.txt","r")
a=file.read()
print(a)

file=open("file.txt","a")
name=input("enter your name:")
place=input("enter your place:")
age=int(input("enter your age:"))
file.write("\n"+name+"\t"+place+"\t"+str(age))
file.close()'''

'''name=input("Enter user name:")
password=input("Enter your password:")
file=open("file.txt","r")
a=file.read().split("\n")
print(a)
for i in a:
    i=i.split("\t")
    print(i)
    if i[0]==name and i[1]==password:
        print("you are login!!!")
        break
else:
    print("you are not login....")'''



'''name=input("enter the name:")
place=input("enetr the place:")
file=open("file.txt","r")
a=file.read().split("\n")
print(a)
for i in a:
    i=i.split("\t")
    print(i)
    if i[0]==name and i[1]==place:
        print("you are login in ff")
        break
else:
    print("you are not login in ff")'''
a="detail:"
for i in range(19):
    file=open("file.txt","a")
    file.write("\n"+a)
    file.close()




