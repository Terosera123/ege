from itertools import product
cou=0
a=[]
n=product(sorted('СТРОКА'), repeat=5)
for i in n:
    cou+=1
    if cou%2==0 and i[0]!='А' and i[0]!='С' and i[0]!='Т' and i.count('О')==2:
        a.append(cou)
print(max(a))