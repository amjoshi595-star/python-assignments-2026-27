def ChkNum(no):
    if no % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

def main():

    num = int(input("Enter numer :"))

    ChkNum(num)

if __name__ == "__main__":
    main()