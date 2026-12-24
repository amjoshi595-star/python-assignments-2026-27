#program to check if number is prime or not

def prime(val):
    flag = True
    if val <= 1:
        flag = False
    elif val > 1:
        for i in range(2,val):
            if(val % i == 0):
                return False
    return flag

def main():
    num = int(input("Enter number :"))

    isprime = prime(num)

    if isprime == False:
        print(num," is not a prime number")
    else:
        print(num," is a prime number")

if __name__ == "__main__":   
    main()