def noOfOdd(n):
    result=0
    while n>0:
        digit=n%10
        if digit%2!=0:
            result+=1
        n=n//10
    return result

n=int(input())
print(noOfOdd(n))
