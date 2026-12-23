f=open(r"C:\Users\User\Desktop\ЕГЭ\ЕГЭ инфа\git\ege\probnik4 polyakov_19\17.txt")
f=[int(i) for i in f]

minn=min([i for i in f if i>0 and i%123==0])

a=[]
c=0
for i in range(len(f)-1):
    fir=f[i]
    sec=f[i+1]
    if fir+sec<minn:
        c+=1
        a.append(fir+sec)
print(c, abs(max(a)))
