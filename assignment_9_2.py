def ChkGreater(n1,n2):

    if(n1 == n2):
        print("both numbers are equal")
    elif(n1 > n2):
        print(n1, " is greater than ", n2)
    else:
        print(n2, " is greater than ", n1)

def main():

    no1 = int(input("Enter first no. : "))
    no2 = int(input("Enter second no. : "))

    ChkGreater(no1,no2)

if(__name__ == "__main__"):
    main()