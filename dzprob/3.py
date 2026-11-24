from ipaddress import *
cou=0

n=ip_network("172.16.80.0/255.255.248.0",0)
for i in n:
    if bin(int(i))[2:].count("1")%2!=0:
        cou+=1
print(cou)