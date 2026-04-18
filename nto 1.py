def printnum(n):
    if n <= 0:
        return
    print(n)
    printnum(n-1)
    print(n)

n=int(input("enter the value "))
printnum(n)
