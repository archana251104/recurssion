def dispfact(n,i):
    if i>n:
        return
    if n%i==0:
        print(i,end=" ")
    dispfact(n,(i+1))

n=int(input("enter the number "))
dispfact(n,1)
print(f"the factor of {n} is ")





