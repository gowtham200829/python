'''
a=["gowtham",45]
print(type(a))  

b=("arul",54)
print(type(b))

print(list(b))
print(tuple(a))

print(b[0])'''

#set

'''s={"arul"," gowtham","afsal","afsal"}
print(type(s))
print(s)


print("arul" in s)
print("kowtham" not in s)


a=set('arul')
b=set('aruljothi')
print(a)
print(b)

print("a-b",a-b)
print("b-a",b-a)'''


#dictionary

'''dic={"name":"arul","age":17,"name":"gowtham","age":17}
print(dic)
print(type(dic))'''


#queue

'''from collections import deque
q=deque(["arul","gowtham","thameem"])
print(q)

q.popleft()
print(q)'''



#dictionary

'''dic={"name":"vijay","age":50,"name":"ajith","age":60}
print(dic)

print(dic.keys())
print(dic.values())
print(dic["name"])
print(dic.items())

dic["place"]="myd"
print(dic)

keys="swetha","meena","raji"
values="rev","atchu"
print(dic.fromkeys(keys,values))


a={"gowtham":"arul"}
dic.update(a)
print(dic)
print(len(dic))


dic.setdefault("afsal","thameem")
print(dic)'''





