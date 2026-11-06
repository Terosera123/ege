def f(x,y):
    if x==y:
        return 1
    if x<y or x==20:
        return 0
    else:
        return f(x-2,y) + f(x-3,y) + f(int(x**(1/2)), y)
print(f(26,3)) #276