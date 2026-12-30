from MarvellousNum import ChkPrime

def ListPrime(a):
    prime_no = list()

    res = False
    
    for i in a:
        res = ChkPrime(i)
        if res == True :
            prime_no.append(i)
    
    print("Prime numbers from list are :",prime_no)

    sum = 0
    for i in prime_no:
        sum = sum + i

    return sum

def main():
    data = list()
    num = 0
    no = int(input("Enter number of elements in list :"))

    for i in range(no):
        num = int(input("Enter number :"))
        data.append(num)    

    print("Entered list is :",data)

    prime_num_sum = ListPrime(data)

    print("Sum of all prime numbers is :",prime_num_sum)

if __name__ == "__main__":
    main()