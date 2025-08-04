class hospital:
    def name(self):
        return("some name")
    def disease(self):
        return("some disease")
    def type(self):
        return("some type")
class hos1(hospital):
    def name(self):
        return("arul")
    def disease(self):
        return("cancer")
    def type(self):
        return("adult")
class hos2(hospital):
    def name(self):
        return("thameem")
    def disease(self):
        return("hair fall")
    def type(self):
        return("child")
class hos3(hospital):
    def name(self):
        return("afsal")
    def disease(self):
        return("heart attack") 
    def type(self):
        return("adult")   
class hos4(hospital):
    def name(self):
        return("jana")
    def disease(self):
        return("corona")
    def type(self):
        return("child")        
class hos5(hospital):
    def name(self):
        return("sebi")
    def disease(self):
        return("pig fever")
    def type(self):
        return("adult")
class hos6(hospital):
    def name(self):
        return("ronaldo")
    def disease(self):
        return("skin cancer")
    def type(self):
        return("adult")
class hos7(hospital):
    def name(self):
        return("messi")
    def disease(self):
        return("brain cancer")
    def type(self):
        return("adult")
n=(hos1(),hos2(),hos3(),hos4(),hos5(),hos6(),hos7())
for i in n:
    print(i.name(),i.disease(),i.type())