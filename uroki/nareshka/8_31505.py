from itertools import product

cou=0
a=[]

n=product(sorted("АКЦЕНТ"),repeat=5)
for i in n:
    cou+=1
    if cou%2==0 and i[0]!="А" and i[0]!="Е" and i[0]!="К" and i.count("Т")>=1:
        a.append(cou)
print(min(a))