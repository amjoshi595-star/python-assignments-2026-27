def fact(val):
    fct = list()
    for i in range(1,val):
        if(val % i == 0):
            fct.append(i)
    return fct

def chk_perfect(num):
    sum = 0

    factors = fact(num)

    for i in factors:
        sum = sum + i

    if (num == sum):
        return True
    else:
        return False

def main():
    num = int(input("Enter number :"))

    chk = chk_perfect(num)

    if num <=0:
        print("Enter number greater than 0")
    elif chk == True:
        print("It is a perfect number")
    else:
        print("Its not a perfect number")

if __name__ == "__main__":
    main()