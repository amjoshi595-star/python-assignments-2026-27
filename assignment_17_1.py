from Arithmetic import Add,Sub,Mult,Div

def main():

    num1 = int(input("Enter first number :"))
    num2 = int(input("Enter second number :"))

    ans = Add(num1,num2)
    print("Addition is :",ans)

    ans = Sub(num1,num2)
    print("Subtraction is :",ans)

    ans = Mult(num1,num2)
    print("Multiplication is :",ans)

    ans = Div(num1,num2)
    print("Division is :",ans)

if __name__ == "__main__":
    main()