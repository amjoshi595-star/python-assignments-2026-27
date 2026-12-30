num = int(input("Enter number :"))

if(num <= 1):
    print("Its not a prime number")
    
for i in range(2,num):
    if(num%i == 0):
        print("Its not prime number")
        break
else:
    print("Its a prime number")