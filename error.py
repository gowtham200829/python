'''try:
    z=0
    print(z)
except:
    print("name 'z' is not defined")



try:
    num=int(input("Enter the number:"))
    a=10/num
except ZeroDivisionError:
    print("num is not divisable by zero!!!")
except ValueError:
    print("invalid input!!")
else:
    print(a)
    
    

try:
    b=10
    a=10+b
    print(a)

except NameError:
    print("variable not defined!!!")
finally:
    print("program executed...")



a="gowtham"
assert a=="gowtham"

print(a)



num=int(input("enter the number:"))
print(num)

if num>0:
    print(num)

try:
    print(a)
except ValueError:
    print(" variable not defined")

finally:
    print("program successfully executed!!!")'''
    



