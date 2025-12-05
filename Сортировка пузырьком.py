a=list(map(str, input().split()))
b=[]
c=0
try:
    a[0]=int(a[0])
except ValueError:
    print("Ошибка")
else:
    for i in range(0,len(a)):
        a[i]=int(a[i])
    for i in range(len(a)):
        for j in range(0, len(a)-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    for i in range(len(a)):
        if a[i] not in b:
            b.append(a[i])
        else:
            c+=1
            continue
    print(b)
    print(f"Количество дубликатов: {c}")
try:
    a[0] = float(a[0])
except ValueError:
    print("Ошибка")
else:
    for i in range(0,len(a)):
        a[i]=float(a[i])
    for i in range(len(a)):
        for j in range(0, len(a)-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
    for i in range(len(a)):
        if a[i] not in b:
            b.append(a[i])
        else:
            c+=1
            continue
    print(b)
    print(f"Количество дубликатов: {c}")
try:
    a[0] = str(a[0])
except ValueError:
    print("Ошибка")
else:
    for i in range(len(a)):
        for j in range(0, len(a)-1-i):
            if len(a[j]) > len(a[j+1]):
                a[j], a[j+1] = a[j+1], a[j]
    for i in range(len(a)):
        if a[i] not in b:
            b.append(a[i])
        else:
            c+=1
            continue
    print(b)
    print(f"Количество дубликатов: {c}")