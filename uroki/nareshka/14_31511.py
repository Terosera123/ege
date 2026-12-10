import string

def perevod(x,sys):
    s=""
    while x:
        s=alph[x%sys] + s
        x=x//sys
    return(s)
alph=string.printable[:22]

a=[]

for i in range(22):
    tw=perevod(i,22)
    ans=int(f"27{tw}98876",22)+int(f"26{tw}51",22) + int(f"711{tw}5",22)
    if ans%21==0:
        a.append(ans//21)
minn=min(a)
print(a[0])