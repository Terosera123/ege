f=open(r"C:\Users\User\Desktop\ЕГЭ\ЕГЭ инфа\git\ege\probnik4 polyakov_19\9-289.csv").readlines()
a=[]
cou=0
for s in f:
    cou+=1
    s=[int(i) for i in s.split(";")]
    if len(set(s))==6:
        minm=sorted(s)
        tvsumm=2*(minm[0]+minm[1]+minm[2])
        summ=minm[3]+minm[4]+minm[5]
        if tvsumm<summ:
            a.append(cou)
print(max(a))