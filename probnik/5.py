
a=[]
for n in range(1000000):
    bin_n=bin(n)[2:]
    if n%2==0:
        bin_n= "11" + bin_n + "11"
    else:
        bin_n = "1"+bin_n+"00"
    if int(bin_n,2)>95:
        a.append(int(bin_n,2))
print(min(a))