def dispfact(n,i):
    if i>n:
        return
    if n%i==0:
        print(i,end=" ")
    dispfact(n,(i+1))

def countfact(n,i,countfactor):
    if i>n:
        return countfactor
    if n%i==0:
        countfactor+=1
    return countfact(n,(i+1),countfactor)

n=int(input("enter the number "))
dispfact(n,1)
print(f"the factor of {n} is ")
res=countfact(n,1,0)
print(f"\n the count of no of factors of {n} is : {res}")





