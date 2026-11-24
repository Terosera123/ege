n=open(r"C:\Users\User\Desktop\ЕГЭ\ЕГЭ инфа\git\ege\probnik2\17_31514.txt").readlines()
n=[int(i) for i in n]

cou=0
a=[]

for i in range(len(n)-1):

    fir = n[i]
    sec = n[i+1]
    minn=min(n)
    if fir%33==minn or sec%33==minn:
        cou+=1
        a.append(fir+sec)

print(cou, max(a))
