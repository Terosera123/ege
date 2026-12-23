cou = 0
with open(r"C:\Users\aleks\OneDrive\Desktop\ЕГЭ инфа\ege\uroki\num3_9_18_22\9.csv") as f:
    for i in f:
        s = [int(z) for z in i.split(";")]
        tri = [k for k in s if s.count(k) == 3]
        dub = [x for x in s if s.count(x) == 2]
        last = [y for y in s if s.count(y) == 1]
        
        if len(tri) == 3 and len(dub) == 2 and len(last) == 2:
            srar = (last[0] + last[1]) / 2
            minpov = min(tri + dub)
            if minpov > srar:
                cou += 1

print(cou)
