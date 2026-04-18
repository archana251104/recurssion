def dispfactor(n,i):
    if i>n:
        return
    if n%i==0:
        print(i,end=" ")
    dispfactor(n,(i+1))  

def countfact(n,i,countfactor):
    if i>n:
        return countfactor
    if n%i==0:
        countfactor+=1
    return countfact(n,(i+1),countfactor)



def dispfactor(n,i):
    if i*i>n:
        return 
    
    if n%i==0:
        print(i,end=" ")
        if i != (n//i):
            print((n//i),end=" ")
    
    dispfactor(n,(i+1))

def countfact(n,i,countfactor):
    if i*i>n:
        return countfactor
    
    if n%i==0:
        countfactor+=1
        if i!=((n//i)):
            countfactor+=1
    return countfact(n, (i+1) , countfactor)

def isprime(n,i,countfactor):
    if i*i>n:
        return countfactor==2
    
    if n%i==0:
        countfactor+=1
        if i!=((n//i)):
            countfactor+=1
    return isprime(n, (i+1) , countfactor)
    

    

n=int(input("enter the number "))
print(f"the factor of {n} is ")
dispfactor(n,1)
res=countfact(n,1,0)
print(f"\n the count of no of factors of {n} is : {res}")
flag=isprime(n,1,0)
if flag:
    print("prime num")
else:
    print(" non prime")