from collections import deque
n,m=map(int,input().split())
lst=[]
for i in range(n):
    _=list(input())
    lst.append(_)

cnt=0
for i in range(n):
    for j in range(m):
        if lst[i][j]=="#":
            dq=deque([(i,j)])
            lst[i][j]="-"
            while dq:
                x,y=dq.popleft()
                for m1,m2 in ((1,0),(0,1),(-1,0),(0,-1)):
                    if 0<=x+m1<n and 0<=y+m2<m and lst[x+m1][y+m2]=="#":
                        dq.append([x+m1,y+m2])
                        lst[x+m1][y+m2]="-"
            cnt+=1
print(cnt)