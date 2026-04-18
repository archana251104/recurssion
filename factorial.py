def sumnum(n):
    if n==0:
        return 0
    return n%10+sumnum(n//10)

n=int(input("enter the num:"))
res=sumnum(n)
print(res)