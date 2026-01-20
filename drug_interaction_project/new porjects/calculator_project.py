print("Welcome  to my calculator")
file_name = "cal.txt"


while True :
    print("Enter the operation to perform\n" \
    "+ , - , * , /  or  history  , clear  , Exit ")

    operation = input("----Enter the operation----").strip().lower()

    if operation == "exit":
        print("thanks for using the calculator--")
        break
    elif operation == "history":

        try:

            with open(file_name , "r") as history_file:
                content = history_file.read()
                if content:
                    print(content)
                else:
                    print("History not found")

        except FileNotFoundError:
            print("--No history file found--")
        continue        

    elif operation == "clear":

        with open(file_name ,"w") as clear_file:
            clear_file.write("")
            print("All history is cleared---")
        continue

    
    elif operation in ["+", "-", "*", "/"]:
                    
             try:

                    num1 = float(input("Enter the number--"))
                    num2 = float(input("Enter the number--"))


                    eq_1 =""

                
                    if operation == "+":
                        result = num1 + num2
                        eq_1 = f"{num1}  + {num2} = {result}"
                        print(eq_1)

                        
                    elif operation == "-":
                        result = num1 - num2 
                        eq_1 = f"{num1} - {num2} = {result}"
                        print(eq_1)

                        

                    elif operation == "*":
                        result = num1 * num2 
                        eq_1 = f"{num1} * {num2} = {result}"
                        print(eq_1)

                       

                    elif operation == "/":
                        if num2 == 0:
                            print("Division can not be done by zeorn value ---")
                            continue
                        result = num1 / num2
                        eq_1 = f"{num1}  / {num2} = {result}"  
                        print(eq_1)

                    if eq_1:    

                         with open(file_name , "a") as write_file:
                           write_file.write(f"{eq_1}\n")
                           print("the operation is saved in file named as cal.txt")
                       

             except ValueError:  
                    print("---Enter the valid number and operation---") 



else:
     print("enter the valid operation--")

print("")     
                       

                    


   

                 
