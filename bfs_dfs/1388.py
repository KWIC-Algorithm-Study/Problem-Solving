n,m=map(int,input().split())
lst=[]
for i in range(n):
    _=list(input())
    lst.append(_)

cnt=0
for i in range(n):
    for j in range(m):
        x=0
        if lst[i][j]=="-":
            lst[i][j]="0" 
            while True:
                x+=1
                if j+x>=m or lst[i][j+x]!="-":
                    break
                lst[i][j+x]="0"
            cnt+=1
        elif lst[i][j]=="|":
            lst[i][j]="0"
            while True:
                x+=1
                if i+x>=n or lst[i+x][j]!="|":
                    break
                lst[i+x][j]="0"
            cnt+=1
print(cnt)