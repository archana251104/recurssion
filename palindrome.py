def intpalindrome(n, rev, temp):
    if n<=0:
        return rev
    rem=n%10
    rev=(rev*10)+rem
    n=n//10
    return intpalindrome(n, rev, temp)

n=int(input(" enter the val of n"))
flag=intpalindrome(n,0, n)
if flag:
    print(f"{n} is a integer palindrome")
else:
     print(f"{n} is not a integer palindrome")
print(f"the reverse number of {n} is {flag}")