'''class student:
    def __init__(self,name,age,grade): 
        self.name=name
        self.age=age
        self.grade=grade
    def display(self):
        print(f"name:{self.name},age:{self.age},grade:{self.grade}")
a=student("gowtham",18,"A")
print(a.name,a.age,a.grade) 
a.display()   '''


'''class employe:
    def __init__(dairy,name,id,salary):
        dairy.name=name
        dairy.id=id
        dairy.salary=salary
    def display(dairy):
        print(f"name:{dairy.name},\nid:{dairy.id},\nsalary:{dairy.salary}")
a=employe("gowtham",4321,5000000)
print(a.name,a.id,a.salary)
a.display()           

class anime:
    def __init__(goku,name,since,profit):
        goku.name=name
        goku.since=since
        goku.profit=profit
    def display(goku):
        print(f"name:{goku.name}\nsince:{goku.since}\nprofit:{goku.profit}")
a=input("enter the anime name:")
b=int(input("enter the year of since:"))
c=int(input("enter the profit:"))
d=anime(a,b,c)
print(d.name,d.since,d.profit)
d.display() 

class bank:
    def __init__(task,account_number,account_name,account_balance):
        task.account_number=account_number
        task.account_name=account_name
        task.account_balance=account_balance
    def display(task):
        print(f"account_number:{task.account_number}\naccount_name:{task.account_name}\naccount_balance:{task.account_balance}")
a=bank(13579102468,"gowtham",50)
print(a.account_number,a.account_name,a.account_balance)
a.display()        '''

#inheritance

'''class student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def display(self):
        print(f"name:{self.name}\nage:{self.age}\ngrade:{self.grade}")
class school(student):
    def __init__(self, name, age, grade, schoolname,total):
        super().__init__( name, age, grade)
        self.schoolname = schoolname
        self.total = total
    def display(self):
        super().display()
        print(f"schoolname:{self.schoolname}\ntotal:{self.total}")
class main(school):
    def __init__(self, name, age, grade, schoolname, total,branch):
        super().__init__(name, age, grade, schoolname, total)
        self.branch = branch
    def display(self):
        super().display()
        print(f"branch:{self.branch}")
a=main("GOWTHAM",20,"A","KALAIMAHAL",101,"SEMBANARKOVIL")
print(a.name,a.age,a.grade,a.schoolname,a.total,a.branch)
a.display()'''

file=open("file.txt","w")
class hospital:
    def __init__(self,hospital_name,hospital_place,hospital_year):
        self.hospital_name=hospital_name
        self.hospital_place=hospital_place
        self.hospital_year=hospital_year
    def display(self):
        print(f"hospital_name:{self.hospital_name}\nhospital_place:{self.hospital_place}\nhospital_year:{self.hospital_year}")
a=input("enter the hospital_name:")
b=input("enter the hospital_place:")
c=int(input("enter the hospital_year:"))
d=hospital(a,b,c)
d.display()
file.write(d.hospital_name+"\n"+d.hospital_place+"\n"+str(d.hospital_year)+"\n")
file.close()