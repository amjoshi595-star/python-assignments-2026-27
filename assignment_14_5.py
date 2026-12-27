evn = lambda a: (a%2 == 0)

def main():
    num = int(input("Enter number:"))

    res = evn(num)

    print("Is number even :",res)

if __name__ == "__main__":
    main()