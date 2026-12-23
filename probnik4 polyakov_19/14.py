def perevod(num,sys):
    s=""
    while num>1:
        chis=alph[num%sys]
        s=chis+s
        num=num//sys
    return s

import string
alph=string.printable[:22]
a=[]
for i in alph:
    # num=perevod(i,22)
    ans=int(f"27{i}98876",22)+int(f"26{i}51",22)+int(f"711{i}5",22)
    if ans%21==0:
        chasn=ans/21
        a.append(i)
        a.append(chasn)
print(a)
#276296118