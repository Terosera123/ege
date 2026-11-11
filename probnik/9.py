n=open(r"C:\Users\User\Desktop\ЕГЭ\ЕГЭ инфа\podg\probnik\09_29962.csv").readlines()
cou=0
a=[]
for z in n:
    cou+=1
    s=[int(i) for i in z.split(',')]
    uniq=[int(i) for i in s if s.count(i)==1]
    tri=[int(i) for i in s if s.count(i)==3]
    if len(uniq)==4 and len(tri)==3:
        arifm=sum(uniq)/len(uniq)
        if arifm > tri[0]:
            a.append(cou)
print(max(a))
