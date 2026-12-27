max_num = lambda a,b,c : max(a,b,c)


def main():
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number:"))
    num3 = int(input("Enter third number:"))

    res = max_num(num1,num2,num3)

    print(res)

if __name__ == "__main__":
    main()