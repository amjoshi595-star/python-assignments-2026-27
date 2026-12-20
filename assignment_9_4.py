def cub(no):
    res = None
    res = no*no*no
    return res

def main():

    no1 = int(input("Enter no. : "))

    ans = cub(no1)

    print("Cube of ", no1, " is : ", ans)
    
if(__name__ == "__main__"):
    main()