n1=int(input("enter number:"))
n2=int(input("enter number:"))

min = lambda n1,n2: n1 if n1 < n2 else n2

print("minimum is:",min (n1,n2))