from ipaddress import *
net=ip_network("95.106.135.150/255.255.255.0",0)
print(net.network_address)