def outer(a):
    def inner (b):
       print(a+b)
    return inner
d=outer(10)
d(5) 