a=[]
def f(x,h):
    if x<=123 and (h==3 or h ==5):
        return 1
    if x<=123 and not(h==5 or h==3):
        return 0
    if x>123 and h==5:
        return 0
    else:
        if h %2!=0:
            return f(x-3,h+1) and f(x-5,h+1) and f(x//2,h+1)
        else:
            return f(x-3,h+1) or f(x-5,h+1) or f(x//2,h+1)
for i in range(124,1000):
    if f(i,1)==1:
        a.append(i)

print(a)
print(sum(a))

#2280