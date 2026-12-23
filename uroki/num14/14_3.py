def perevod(x,sys):
    s=[]
    tsk=""
    while x!=0:
        s.append(num[x%sys])
        x=x//sys
    for i in s:
        tsk=i+tsk

    return(tsk)
cou=0
num = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O"]
ans=3*3125**8+2*625**7-4*625**6+3*125**5-2*25**4-2025

while ans!=0:
    if str(ans%25) in '0':
        cou+=1
    ans=ans//25


print(cou)
