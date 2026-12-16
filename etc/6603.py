from itertools import combinations

while True:
    lst=list(map(int,input().split()))

    if lst[0]==0:
        break
    x=lst.pop(0)
    
    result=[]
    for comb in combinations(lst,6):
        print(*comb)
    print()