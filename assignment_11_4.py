#program to accept input and print count of digits
def digit_reverse(val):
    rev = "" 
    
    for i in val:
        rev = i + rev
    return rev
    
def main():
    num = input("Enter number :")

    ans = digit_reverse(num)

    print("Reversed numbers in",num,"is",ans)

if __name__ == "__main__":
    main()