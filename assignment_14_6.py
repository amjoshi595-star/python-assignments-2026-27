odd = lambda a: (a%2 == 1)

def main():
    num = int(input("Enter number:"))

    res = odd(num)

    print("Is number odd :",res)

if __name__ == "__main__":
    main()