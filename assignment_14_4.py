min = lambda a,b : a if a<b else b


def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))

    res = min(num1,num2)

    print(res)

if __name__ == "__main__":
    main()