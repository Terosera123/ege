from ipaddress import *
n=ip_network("146.180.173.153/255.192.0.0",strict=False)
print(n.broadcast_address)