print("**************************")
print("Simple Calculator")
print("**************************")
user_choice="y"
user_choice=input("Do you want to perform the calculation (y/n) : ").lower()
while user_choice=="y":
    try:
        print("----------------------------------------------")
        num1=int(input("enter the 1st number: "))
        num2=int(input("enter the 2nd number: "))
        print("-----------------------------------------------")
        print("Select the operations to perform:\n 1. Addition : \"+\" \n 2. Substraction : \"-\" \n 3. Division : \"/\" \n 4. Multiplication : \"*\"")
        operator=input("Enter the operator: (+,-,/,*) : ")
        print("-----------------------------------------------")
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
    print("----------------------------------------------")
    user_choice=input("Do you want to perform the calculation (y/n) : ").lower()
    