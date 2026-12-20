def fact(no):
    ans = 1
    for i in range(no,0,-1):
        ans = ans * i
    print(ans)

def main():
    no1 = int(input("Enter number : "))

    fact(no1)

if(__name__ == "__main__"):
    main()