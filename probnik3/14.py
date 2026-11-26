def perev(x, sys):
    s = ''
    while x > 0:
        s = str(x % sys) + s
        x = x // sys
    return s

chislo = 2345

duo = perev(chislo, 2)
three = perev(chislo, 3)
four = perev(chislo, 4)
five = perev(chislo, 5)
six = perev(chislo, 6)
seven = perev(chislo, 7)
eight = perev(chislo, 8)
nine = perev(chislo, 9)
ten = perev(chislo, 10)

summduo = sum(map(int, duo))
summthree = sum(map(int, three))
summfour = sum(map(int, four))
summfive = sum(map(int, five))
summsix = sum(map(int, six))
summseven = sum(map(int, seven))
summeight = sum(map(int, eight))
summnine = sum(map(int, nine))
summten = sum(map(int, ten))

print(summduo, summthree, summfour, summfive, summsix, summseven, summeight, summnine, summten)
