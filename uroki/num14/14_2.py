def perevod(x,sys):
    s=[]
    tsk=""
    while x!=0:
        s.append(num[x%sys])
        x=x//sys
    for i in s:
        tsk=i+tsk

    return(tsk)

a=[]
nums=list("0123456789ABCDEFGHIJKL")
for i in nums:
    prim=int(f"27{i}98876",22)+int(f"26{i}51",22)+int(f"711{i}5",22)
    if prim %21==0:
        a.append(i)
x=min(a)
print((int(f"27{x}98876", 22) + int(f"26{x}51", 22) + int(f"711{x}5", 22)) // 21)