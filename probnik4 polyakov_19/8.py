def perev(num,sys):
    s=""
    while num>1:
        s=str(num%sys)+s
        num=num//sys
    return int(s)
c=0
alph="0123456789ABC"
for i in "123456789ABC":
    for i2 in alph:
        for i3 in alph:
            for i4 in alph:
                for i5 in alph:
                    for i6 in alph:
                        number=i+i2+i3+i4+i5+i6
                        number=number.replace("A","X").replace("B","X").replace("C","X")
                        if number.count("0")>=2 and number.count("X")==2 and "XX" in number:
                            c+=1
print(c)
