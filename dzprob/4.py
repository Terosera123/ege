def f(x,y):
    if x==y:
        return 1
    if x>22 or x==8 or x==15:
        return 0
    else:
        return f(x+1,y) + f(x+2,y) + f(x*3,y)
print(f(3,10)*f(10,22))