num=[0,1,2,3,4,5,6,7,8,9,"A","B","C","D","E","F","G","H","I","J","K","L"]
a=[]
for i in num:
    str=int(f"27{i}98876",22)+int(f"26{i}51",22)+int(f"711{i}5",22)
    if str%21==0:
        a.append(i)
minn=a[0]
print((int(f"27{minn}98876",22)+int(f"26{minn}51",22)+int(f"711{minn}5",22))//21)
