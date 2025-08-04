list=[]
n=int(input("Enter the number of details:"))
for i in range(4):
    print("Enter the ",i, " details:")
    name=input("Enter the name:")
    age=int(input("Enter the age:"))
    place=input("Enter the place:")
    dic={"name":name,"age":age,"place":place}
    list.append(dic)
print(list)
