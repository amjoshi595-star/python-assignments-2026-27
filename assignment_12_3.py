arith = lambda a,b:[a+b,a-b,a*b,a/b]

def main():
    num1 = int(input("Enter first numer :"))
    num2 = int(input("Enter second numer :"))

    ans = list()

    ans = arith(num1,num2)

    print("Addition = ",ans[0])
    print("Subtraction = ",ans[1])
    print("Multiplcation =",ans[2])
    print("Division =",ans[3])

if __name__ == "__main__":
    main()