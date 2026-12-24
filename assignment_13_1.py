rect_area = lambda a,b : a*b

def main():
    length = int(input("Enter Length :"))
    width = int(input("Enter Width :"))

    area = rect_area(length,width)
    print("Area of rectangle :",area)

if __name__ == "__main__":
    main()