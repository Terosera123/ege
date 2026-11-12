from itertools import *
cou=0
n=product(sorted("ЭТАН"),repeat=5)
for i in n:
    if (i.count("Э")==1 and i.count("А")==0) or (i.count("Э")==0 and i.count("А")==1):
        cou+=1
print(cou)