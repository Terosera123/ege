from ipaddress import *
n=ip_network("95.106.135.150/255.255.255.0",0)
print(n.network_address)