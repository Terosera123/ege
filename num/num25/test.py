def post(n):
    fl=0
    for x in range(2, int(n**0.5)+1):
        if n%x==0:
            fl=1
            break
    return fl
a=[]
for i in range(173225, 217438):
    mnoz = []
    for h in range(2, int(i**0.5) + 1):
        if i % h == 0:
            if post(h) == 0:
                mnoz.append(h)
            if h != i // h and post(i // h) == 0:
                mnoz.append(i // h)
    last = [x % 10 for x in mnoz]
    if len(mnoz) == 2 and mnoz[0] * mnoz[1] == i and len(set(last)) == 1:
        a.append(i)

print(len(a), min(a))

#https://3.shkolkovo.online/catalog/4450/49389







# c=0
# delit=[]
# for i in range(173225,217437):
#     mnoz=[int(h) for h in range(1,int(i**0.5+1)) if i%h==0 and post(h)==0]
#     last=[int(i) for i in mnoz[-1:]]
#     for z in range(len(mnoz)):
#         if len(mnoz)>=2:
#             if i%z==0 and post(z)==0 and set(last)==len(mnoz)-2:
#                 a.append(i)
# print(len(a),min(a))