a=[]

def f(x,y,h):
    if x+y>=133 and (h==3 or h==5):
        return 1
    if x+y<133 and h==5:
        return 0
    if x+y>=133 and not(h==3 or h==5):
        return 0
    else:
        if h%2==0:
            return f(x+4,y,h+1) or f(x,y+4,h+1) or f(x*2,y,h+1) or f(x,y*2,h+1)
        else:
            return f(x+4,y,h+1) and f(x,y+4,h+1) and f(x*2,y,h+1) and f(x,y*2,h+1)

for i in range(1000000):
    if f(17, i,1) == 1:
        a.append(i)
print(a)