def swap1(a,b):
    a=a^b
    b=a^b
    a=a^b
    print("After swapping : a = ",a ,"b = ",b)

def swap2(a,b):
    a=(a&b)+(a|b)
    b=a+(~b)+1
    a=a+(~b)+1
    print("After swapping : a = ",a ,"b = ",b)

a=int(input("enter the value of first number : "))
b=int(input("enter the value of second number : "))
swap1(a,b)
swap2(a,b)