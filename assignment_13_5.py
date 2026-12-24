def grade(val):
    txt = ""
    if(val >= 75):
        txt = "Distinction"
    elif(val in range(60,75)):
        txt = "First class"
    elif(val in range(50,60)):
        txt = "Second class"
    else:
        txt = "Fail"
    return txt

def main():
    marks = int(input("Enter Marks :"))

    result = grade(marks)

    print("Result :",result)

if __name__ == "__main__":
    main()