a=[]
for i in range(12345,54321+1):
    list=[int(h) for h in range(1,int(i**0.5)+1)]
    if len(list)==2:
        if list[0]>0 and list[1]>0:
            a.append(a)
print(len(a))


#https://3.shkolkovo.online/catalog/4450/13988

#доделать