mult = lambda a,b: a*b

def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))

    res = mult(num1,num2)

    print("Multiplication = ",res)

if __name__ == "__main__":
    main()