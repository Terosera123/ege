# def post(n):
#     fl=0
#     for x in range(2, int(n**0.5)+1):
#         if n%x==0:
#             fl=1
#             break
#     return fl

a=[]

nums=[int(i) for i in range(1072,8793) if i%101==0 and i%11!=0 and i%13!=0 and i%17!=0]
arif=(nums[0]+nums[-1])//2
print(len(nums),arif)

#https://3.shkolkovo.online/catalog/4450/6366