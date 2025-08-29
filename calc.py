def add(a,b):
    return a+b
def subtract(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b==0:
        return "error"
    return a/b

def power(a,b):
    return a**b


while True:
    print("Select Operator")
    print("For Addition press 1")
    print("For Subtraction press 2")
    print("For Multiplication press 3")
    print("For Division press 4")
    print("For Sqare press 5")
    
    choice=int(input("Enter your choice :"))
    
    if choice == 0:
        print("Exiting Calculator... Goodbye!")
        break
    
    a=float(int(input("Enter a num :")))
    b=float(int(input("Enter a num :")))
    
    
    
    if choice==1:
            print("Result",add(a,b))
            print("-"*30)
    elif choice==2:
            print("Result",subtract(a,b))
            print("-"*30)
    elif choice==3:
            print("Result",multiplication(a,b))
            print("-"*30)
    elif choice==4:
            print("Result",division(a,b))
            print("-"*30)
    elif choice==5:
            print("Result",power(a,b))
            print("-"*30)
    else:
            print("Choose a valid operator") 
            print("-"*30)