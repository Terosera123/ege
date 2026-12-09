a=[]

for n in range(100000):
    bin_n=bin(n)[2:]
    if n%2==0:
        bin_n= bin_n + bin(bin_n.count("1"))[2:]
    else:
        bin_n = "1" + bin_n + "00"
    r=int(bin_n,2)
    if r < 1000:
        a.append(n)

print(max(a))