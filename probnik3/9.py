n=open(r"C:\Users\aleks\OneDrive\Desktop\ЕГЭ инфа\ege\probnik3\9-181.csv").readlines()
cou=0
for i in n:
    s=[int(i) for i in i.split(";")]
    maxx=max(s)
    proizv=(s[0]*s[1]*s[2]*s[3])/maxx
    if proizv%maxx==0:
        cou+=1

print(cou)
