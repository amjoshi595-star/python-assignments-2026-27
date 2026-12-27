div = lambda a: (a%5 == 0)

def main():
    num = int(input("Enter number:"))

    res = div(num)

    print("Is number divisible by 5 :",res)

if __name__ == "__main__":
    main()