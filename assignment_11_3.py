#program to accept input and print count of digits
def digit_sum(val):
    sum = 0
    for i in(val):
            sum = sum + int(i)
    return sum
    
def main():
    num = input("Enter number :")

    ans = digit_sum(num)

    print("sum of all digits in",num,"is :",ans)

if __name__ == "__main__":
    main()