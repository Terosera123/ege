nums=[]
dicou=[]


for i in range(111111,777777+1):
    nums.append(i)
    div=set()
    for diver in range(2,int(i**0.5)+1):
        if i%diver==0:
            div.add(diver)
            div.add(i // diver)
    dicou.append(len(div))

maxx=max(dicou)
idx=dicou.index(maxx)
print(maxx, nums[idx])

#720720

#https://3.shkolkovo.online/catalog/4450/13990