def perevod(x,sys):
    s=[]
    tsk=""
    while x!=0:
        s.append(nums[x%sys])
        x=x//sys
    for i in s:
        tsk=i+tsk
    return(tsk)
import string
a=[]
nums=string.printable[:7]
for i in range(2030,0,-1):
    prim=7**170+7**100-i
    if perevod(prim,7).count("0")==70:
        a.append(i)
x=max(a)
print(x)