def findgcd(n1,n2,i,hcf):
    if i>n1 or i>n2:
        return hcf
    if n1%i==0 and n2%i==0:
        hcf=i
    return findgcd(n1,n2,(i+1),hcf)

def findhcf(n1,n2):
    if n1==0:
        return n2
    if n1<n2:
        n1,n2=n2,n1
    return findhcf((n1%n2),n2)

    
n1=int(input("enter n1 : "))
n2=int(input("enter n2 : "))
res=findhcf(n1,n2)
print(res)