def sqr(no):
    res = None
    res = no*no
    return res

def main():

    no1 = int(input("Enter no. : "))

    ans = sqr(no1)

    print("Sqaure of ", no1, " is : ", ans)
    
if(__name__ == "__main__"):
    main()