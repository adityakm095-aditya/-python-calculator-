def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide (a,b):
    if b==0:
        return "error! divison by zero."
    
    else:
        return a/b
    print("===== simple python calculator=====")
    
    while True:
        print("\n select operation:")
        print("1.add")
        print("2.subtract")
        print("3.multiply")
        print("4.divide")
        print("5.exit")
        choice=input("enter your choice(1/2/3/4/5):")
        
        if choice=="5":
            print("exting...thankyou of using calculator!")
            break
        num1= float(input("enter first number:"))
        num2= float(input("enter second number:"))
        if choice=='1':
            print(f"Result:{num1}+{num2}={add(num1,num2)}")
            
        elif choice =='2':
            print(f"Result: {num1}-{num2}={subtract(num1,num2)}")
            
        elif choice =='3':
            print(f"Result:{num1}*{num2}={multiply(num1,num2)}")
            
        elif choice =='4':
            print(f"Result:{num1}/{num2}={divide(num1,num2)}")
            
        else:
            print("Invalid input! please choose a valid option.")