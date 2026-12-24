def binary(val):
    b_num = ""

    while val > 0:
        b_num = str(val%2) + b_num
        val = val//2
    
    return b_num

def main():
    num = int(input("Enter number :"))
    ans = binary(num)

    print("Binary number for",num,"is :",ans)


if __name__ == "__main__":
    main()
