add = lambda a,b: a+b

def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))

    res = add(num1,num2)

    print("Addition = ",res)

if __name__ == "__main__":
    main()