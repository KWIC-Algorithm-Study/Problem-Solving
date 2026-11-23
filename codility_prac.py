def solution(s):
    
    lst=s.split( )
    alp=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','Q','W','E','R','T','Y','U','I','O','P','A','S','D','F','G','H','J','K','L','Z','X','C','V','B','N','M']
    num=[0,1,2,3,4,5,6,7,8,9]
    max_leng=-1
    for i in lst:
        alp_cnt=0
        num_cnt=0
        
        for j in range(len(str(i))):
            if i[j] in alp:
                alp_cnt+=1
            elif i[j] in num:
                num_cnt+=1
        if alp_cnt%2==0 and num_cnt%2==1:
            max_leng=max(max_leng, alp_cnt+num_cnt)
    
    return max_leng

# 알파벳대소문자, 정수
# 정수개수는 홀수
# 알바펫 개수는 짝수

이거 왜틀린거야
```
