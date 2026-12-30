def f(A):
    for x in range(1001):
        for y in range(1001):
            cond=(x>A) or (y>A) or (x+2*y<80)
            if cond == False:
                return False
    return True


for A in range(1,1001):
    if f(A)== True:
        print(A)