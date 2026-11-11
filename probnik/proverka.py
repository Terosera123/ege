a=[]
def f(x,h):
    if x<=15 and h==3:
        return 1
    if x>15 and h==3:
        return 0
    if x<=15 and h!=3:
        return 0
    else:
        if h%2==0:
            return f(x-3,h+1) or f(x-7,h+1) or f(x//4,h+1)
        else:
            return f(x-3,h+1) and f(x-7,h+1) and f(x//4,h+1)
for i in range(100000):
    if f(i, 1)==1:
        a.append(i)
print(a)