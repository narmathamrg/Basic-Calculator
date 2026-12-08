print("Welcome to Basic Calculator")
num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))
print("Operations performed")
print("1)Addition\n2)Subtraction\n3)Multiplication\n4)Division\n5)Modulus")
choice=int(input("Enter your choice:  "))
if choice==1:
    result=num1+num2
    print("Addition of Two numbers",result)
elif choice==2:
    result=num1-num2
    print("Subtraction of Two numbers",result)
elif choice==3:
    result=num1*num2
    print("Multiplication of Two numbers",result)
elif choice==4:
    if num2==0:
        print("Division by zero is not possible")
    else:
        result=num1/num2
        print("Division of Two numbers",result)
elif choice==5:
    if num2==0:
        print("Modulus by zero is not possible")
    else:
        result=num1%num2
        print("Modulus of Two numbers",result)
else:
    print("Invalid choice")        
print("Thank you for using Basic Calculator")    