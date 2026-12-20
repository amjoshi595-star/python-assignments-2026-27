#predict output:

def fun():
    x = 10
    print(x)

fun()
print(x)

#the ouput will print 10 as output of function fun() and then it will throw error because x is not defined.
#this is happening because x is defined insider the fun() which is local variable to that function.
#the error will be NameError as 'x' is not defined globally.