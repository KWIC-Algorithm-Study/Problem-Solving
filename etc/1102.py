import math
x=int(input())

for i in range(x):
    x1,y1,r1,x2,y2,r2=map(int,input().split())
    dist=math.sqrt((x1-x2)**2 + (y1-y2)**2)

    if dist==0:
        if r1==r2:
            print(-1)
        else:
            print(0)
    else:
        if r1+r2==dist or abs(r1-r2)==dist:
            print(1)
        elif r1+r2>dist and abs(r1-r2)<dist:
            print(2)
        else:
            print(0)
