n,x,y=map(int,input().split())
lst=[i for i in range(1,n+1)]

cnt=1
flag=True

while flag:
    if len(lst)==1:
        print(-1)
        break
    temp=[]
    for i in range(0,len(lst),2):   
        try:
            lst[i + 1]
        except IndexError:
            temp.append(lst[i])
        else:
            if (x==lst[i] and y==lst[i+1]) or (x==lst[i+1] and y==lst[i]):
                print(cnt)
                flag=False
                break
            elif x==lst[i]:
                temp.append(lst[i])
            elif x==lst[i+1]:
                temp.append(lst[i+1])
            
            elif y==lst[i]:
                temp.append(lst[i])
            elif y==lst[i+1]:
                temp.append(lst[i+1])
            else:
                temp.append(lst[i])

    cnt+=1
    lst=temp
