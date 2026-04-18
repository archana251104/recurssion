def fiboseq(n1,n2,pos):
    if pos<=0:
        return
    print(n1,end=" ")
    return fiboseq(n2,(n1+n2),(pos-1))

pos=int(input("enter the val"))
fiboseq(0,1,pos)
