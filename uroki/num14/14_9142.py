# def perevod(x,sys):
#     s=[]
#     tsk=""
#     while x!=0:
#         s.append(num[x%sys])
#         x=x//sys
#     for i in s:
#         tsk=i+tsk
#     return(tsk)

import string
a=[]
nums=(string.digits + string.ascii_uppercase)[:19]

for i in nums:
    prim=int(f"76{i}79645",19)+int(f"35{i}42",19)+int(f"332{i}6",19)
    if prim %18==0:
        a.append(i)
x=min(a)
print((int(f"76{x}79645",19)+int(f"35{x}42",19)+int(f"355{x}6",19)) // 21)