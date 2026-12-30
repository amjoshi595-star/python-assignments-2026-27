def numcount(a,b):
    cnt = 0

    for i in b:
        if(i == a):
            cnt = cnt + 1
    return cnt

def main():
    data = list()
    num = 0
    no = int(input("Enter number of elements in list :"))

    for i in range(no):
        num = int(input("Enter number :"))
        data.append(num)

    print("Entered list is :",data)

    no1 = int(input("Enter number to be searched in list :"))

    cnt = numcount(no1,data)

    print("count of",no1,"in given is list is :",cnt)

if __name__ == "__main__":
    main()