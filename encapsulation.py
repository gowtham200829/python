'''class student:
    def __init__(self, name, age, grade):
        self.__name = name
        self.__age = age
        self.grade = grade
    def gettername(self):
        return self.__name 
    def getterage(self):
        return self.__age
    def setterage(self,age):
        self.__age=age
    def settername(self,name):
        self.__name=name
stu=student("Gowtham",20,"A")
print(str(stu.getterage())+"\n"+stu.gettername())
stu.setterage(21)
stu.settername("Gowtham Rowdy")
print(str(stu.getterage())+"\n"+stu.gettername())'''

'''class bank:
    def __init__(self, name, password):
        self.name = name
        self.__password = password
    def getpassword(self):
        return self.__password
    def setpassword(self,password):
        self.__password=password
a=bank("gowtham",12345)        
print(a.getpassword())
a.setpassword(12346)
print(a.getpassword())'''

class instagram:
    def __init__(self,username, password):
        self.username = username
        self.__password = password
    def getpassword(self):
        return self.__password
n=int(input("enter the password"))    
a=instagram("goxxam_29",n)
print(a.getpassword())
if a.getpassword()==12345:
    print("login sucessfull")
else:
    print("login failed")
