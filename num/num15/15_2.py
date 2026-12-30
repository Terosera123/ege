def f(A):
    for x in range(1,1001):
        cond=(x%25==0) <= ((not(x%A==0)) <= (not(x%60==0)))
        if cond==False:
            return False
    return True


for A in range(1,1001):
    if f(A)==True:
        print(A)