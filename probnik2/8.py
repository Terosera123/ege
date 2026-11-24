from itertools import product

count=0
a=[]

n=product(sorted("АКЦЕНТ"),repeat=5)

for i in n:
    count+=1
    if (i[0]!="А" and i[0]!="Е" and i[0]!="К") and i.count("Т")>=1 and count%2==0:
        a.append(count)
print(min(a))