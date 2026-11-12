n=6
bin_n=bin(n)[2:]
if bin_n.count("1")%2==0:
    bin_n="10"+bin_n[2:] +"0"
else:
    bin_n="11"+bin_n[2:] +"1"
print(int(bin_n,2))