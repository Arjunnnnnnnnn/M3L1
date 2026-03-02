def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "NOT POSSIBLE"
    else:
        return a/b
while True:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    print("1.ADD\n2.SUBTRACT\n3.MULTIPLY\n4.DIVIDE\n5.EXIT")
    x=int(input("Choose from 1 to 5: "))
    if x==1:
        print(a,"+", b,"=", add(a,b))
    elif x==2:
        print(a,"-", b,"=", subtract(a,b))
    elif x==3:
        print(a,"*", b,"=", multiply(a,b))
    elif x==4:
        print(a,"/", b,"=", divide(a,b))
    elif x==5:
        print("Exiting...") 
        break
    else:
        print("Invalid input.")

 

