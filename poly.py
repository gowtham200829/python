'''class person:
    def name(self):
        return("some name")
    def age(self):
        return("some age")
    def place(self):
        return("some place")
class per1(person):
    def name(self):
        return("John")
    def age(self):
        return("25")
    def place(self):
        return("myd")
class per2(person):
    def name(self):
        return("Arul")
    def age(self):
        return("20")
    def place(self):
        return("chennai")
gowtham=[per1(),per2()]
for i in gowtham:
    print(i.name(),i.age(),i.place())'''


class employe:
    def name(self):
        return("some name")
    def job(self):
        return("some job")
    def heigth(self):
        return("some heigth")
    def colour(self):
        return("some colour")
class emp1(employe):
    def name(self):
        return("John")
    def job(self):
        return("software")
    def heigth(self):
        return("short")
    def colour(self):
        return("white")
class emp2(employe):
    def name(self):
        return("Arul")
    def job(self):
        return("driver")
    def heigth(self):
        return("tall")
    def colour(self):
        return("sandle")
class emp3(employe):
    def name(self):
        return("babu")
    def job(self):
        return("teacher")
    def heigth(self):
        return("medium")
    def colour(self):
        return("black")
class emp4(employe):
    def name(self):
        return("subash")
    def job(self):
        return("engineer")
    def heigth(self):
        return("tall")
    def colour(self):
        return("white")
a=[emp1(),emp2(),emp3(),emp4()] 
for i in a:
    print(i.name(),i.heigth(),i.job(),i.colour())
        
        



