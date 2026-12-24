#program to accept input and print count of digits
def digit_count(val):
    return len(val)
    
def main():
    num = input("Enter number :")

    count = digit_count(num)
    print("The count of digits in ",num, " is", count)

if __name__ == "__main__":
    main()