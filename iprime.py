n=int(input("enter a number:")) 
if n<=1:
    print("it is a not a prime number\n")
else:
    for i in range(2,n//2):
        if(n%i==0):
                print("it is a not a prime number\n")
                break
        else:
                print("given number is prime number\n",n)
                
                

    