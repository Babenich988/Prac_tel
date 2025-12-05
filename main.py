word=str(input())
all=list(word)
a=all[0]
while len(all)!=0:
    res1=f'{all[0]}->{all.count(all[0])}'
    if all.count(all[0])>1:
        print(res1)
    elif all.count(all[0])==1:
        print(res1)
        continue
    i=0
    while len(all)!=0:
        if all[i]==a:
            all.remove(a)
        elif all.count(a)==0:
            a=all[0]
            break
        elif all[i]!=a:
            i+=1
        elif i>len(all):
            i-=1
            break