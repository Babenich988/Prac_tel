r=str(input())
if ", " in r:
    b=r.replace(",","")
    c=b.split()
    res = list(c)
    for i in range(len(res)):
        res[i] = int(res[i])
    res1 = sorted(res, reverse=True)
    print(res1[0], res1[1], res1[2])
elif " " in r:
    b=r.split()
    res = list(b)
    for i in range(len(res)):
        res[i] = int(res[i])
    res1 = sorted(res, reverse=True)
    print(res1[0], res1[1], res1[2])
elif "," in r:
    b=r.replace(","," ")
    c=b.split()
    res = list(c)
    for i in range(len(res)):
        res[i] = int(res[i])
    res1 = sorted(res, reverse=True)
    print(res1[0], res1[1], res1[2])
else:
    print(r)
    res=list(r)
    for i in range(len(res)):
        res[i]=int(res[i])
    res1=sorted(res, reverse=True)
    print(res1[0], res1[1], res1[2])