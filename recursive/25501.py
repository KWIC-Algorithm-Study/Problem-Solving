def ispal(start,end,str):
    global cnt
    if end<=start:
        return 1,cnt
    if str[start]==str[end]:
        cnt+=1
        return ispal(start+1,end-1,str)
    else:
        return 0, cnt
n=int(input())
for i in range(n):
    x=input()
    cnt=1
    print(*ispal(0,len(x)-1,x))
    