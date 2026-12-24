#program to print factors of entered number

def fact(val):
    fct = list()    

    for i in range(1,val+1):
        if(val % i == 0):
            fct.append(i)
    
    return fct
    
def main():
    num = int(input("Enter number : "))

    ans = fact(num)

    print("Factors are : ",ans)

if __name__ == "__main__":
    main()