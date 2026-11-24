n = open(r"C:\Users\User\Desktop\ЕГЭ\ЕГЭ инфа\git\ege\probnik2\9_31506(1).csv").readlines()

count=0
a=[]

for z in n:
    count+=1
    s=[int(i) for i in z.split(",")]
    if len(set(s)) == len(s):
        maxx=max(s)
        minn=min(s)
        if 2*(maxx+minn)>(sum(s)-maxx-minn):
            a.append(count)
print(len(a))
