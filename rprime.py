def prime(n,i):
    if n<=1:
        return 0
    if i>n//2:
        return 1
    if n%i==0:
        return 0
    return prime(n,i+1)
n=int(input("enter no"))
if prime(n,2):
    print(n,",it is a prime number")
else:
     print(n,",it is not a prime number")