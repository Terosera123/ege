from itertools import product

cou=0

n=product(sorted("КАЛИЙ"), repeat=6)
for i in n:
    if i.count("Й")<=1 and i[0]!="Й":
        if (i[-1] == "Й" and i[-2]!="И") or i[-1]!="Й":
            cou+=1
print(cou)