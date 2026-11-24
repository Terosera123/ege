import sys
sys.setrecursionlimit(100000)

def f(x,y):
    if x==y:
        return 1
    if x>y:
        return 0
    else:
        s=str(x)
        if len(s)>1 and s[-2] < s[-1]:
            
            new=int(s[:-2] + s[-1] + s[-2])
            return f(x+1,y) + f(new,y)
        else:
            return f(x+1,y)
print(f(100,141))