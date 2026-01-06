def armstrong(n):
    temp=n
    length=len(str(n))
    result=0
    while n>0:
        digit=n%10
        result+=digit**length
        n=n//10
    if temp==result:
        return True
    else:
        return False



n=int(input())
print(armstrong(n))
