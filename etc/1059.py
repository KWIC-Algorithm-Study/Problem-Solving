l=int(input())
s=list(map(int,input().split()))
n=int(input())

if n in s:
    print(0)
s.append(0)
s.sort()
for i in range(0,len(s)-1):
    if s[i]<n<s[i+1]:
        cnt=0
        # [0, 1, 7, 10, 14]
        #  4
        # j는 2,3,4
        for j in range(s[i]+1,n+1):
            for k in range(max(j+1,n),s[i+1]):
                # print(j,k)
                cnt+=1
        print(cnt)