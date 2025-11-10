print("CLI Calculator")

while True:
    mode = input("Select Mode: e=Expression, s=Simple, q=Quit\n> ").lower()

    if mode == "e":
        exp = input("Enter expression: ")
        try:
            print("Result is:", eval(exp))
        except Exception as e:
            print("Error:", e)

    elif mode == "s":
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            op = input("Enter operator (+, -, *, /): ")

            if op == '+':
                print("Result is:", a + b)
            elif op == '-':
                print("Result is:", a - b)
            elif op == '*':
                print("Result is:", a * b)
            elif op == '/':
                if b == 0:
                    print("Division by zero error")
                else:
                    print("Result is:", a / b)
            else:
                print("Invalid operator")
        except Exception as e:
            print("Error:", e)

    elif mode == "q":
        print("Bye and Thank you for using 😜")
        break

    else:
        print("Invalid mode selected.")
