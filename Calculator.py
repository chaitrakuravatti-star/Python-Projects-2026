print("Simple Calculator")
try:

    num1=int(input("enter thefirst number: "))
    num2=int(input("enter the second number: "))
    print("Select the operations to perform:\n 1. Addition : \"+\" \n 2. Substraction : \"-\" \n 3. Division : \"/\" \n 4. Multiplication : \"*\"")
    operator=input("Enter the operator: (+,-,/,*) : ")
    match operator:
        case "+":
            print(f"Result of {num1} + {num2} is ", num1 + num2 )
        case "-":
            print(f"Result of {num1} - {num2} is ", num1 - num2 )
        case "/":
            print(f"Result of {num1} / {num2} is ", num1 / num2 )
        case "*" :
            print(f"Result of {num1} * {num2} is ", num1 * num2 )
        case _: 
            print("Enter the valid operator..!!!\n Enter the operator: (+,-,/,*) ")
except Exception as e:
    print("Enter the valid value..!!!")

