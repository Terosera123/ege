from ipaddress import *
cou=0
net=ip_network("172.16.168.0/255.255.248.0",0)
for i in net:
    bin_i=bin(int(i))[2:]
    if bin_i.count("1")%5!=0:
        cou+=1
        print(bin_i)
print(cou)