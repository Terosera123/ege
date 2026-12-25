prost=[4,9,16,25,36,49,64,81]
cou=0


for i in range(20211209, 20220126+1):
    div=set()
    prost=[4,9,16,25,36,49,64,81]
    for dl in range(2, int(i**0.5)+1):
        if i%dl==0:
            div.add(dl)
            div.add(i//dl)
    div=sorted(div)
    if len(div)==3 and div[0] in prost and div[1] in prost and div[2] in prost:
        cou+=1

print(cou)

#доделать 

#https://3.shkolkovo.online/catalog/4450/13991