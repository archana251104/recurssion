def printnum1(n):    #prints 4
    print(n)
    printnum2(n-1)

def printnum2(n):     #prints 3
    print(n)
    printnum3(n-1)

def printnum3(n):       #prints 2
    print(n)
    printnum4(n-1)

def printnum4(n):         #prints 1
    print(n)

n=4
printnum1(n)

