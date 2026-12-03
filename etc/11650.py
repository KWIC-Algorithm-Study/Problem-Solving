x=int(input())
lst=[]
for i in range(x):
    l=list(map(int,input().split()))
    lst.append(l)
lst.sort()
for a,b in lst:
    print(a,b)