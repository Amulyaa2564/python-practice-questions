def palindrome(n):
    temp=n
    result=0
    while temp>0:
        digit=temp%10
        result=(result*10)+digit
        temp=temp//10
    if n==result:
        return True
    else:
        return False
        


n=int(input())
print(palindrome(n))
