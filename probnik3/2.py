print ("x y z")
for x in range(2):
    for y in range(2):
        for z in range(2):
            if (x and y) or (not(x) and not(z)) == 1:
                print(x,y,z)