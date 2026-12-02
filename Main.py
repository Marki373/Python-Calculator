import time

prev_calc = []   #stored previous calculation, it stores what user calulated before and prints it out that he can see what he used

def calculation(n1, n2, operation,opr_symbol):
    res = operation(n1,n2)
    func_input = (input("\n do you want to use your previous calc? yes/no: ")).lower()
    if func_input == "no":
        prev_calc.append(res)
        print("your calcultion is", n1, opr_symbol, n2, "=", res)
        return res
    elif func_input == "yes":
        Last_calc_item = prev_calc[-1]
        prev_calc.append(res)
        res =  operation(res,Last_calc_item)
        print("your calcultion is", n1, opr_symbol, n2, "=", res)
        time.sleep(2)        
        return res    
    else:
        print("invalid input")
        return  

def add(n1, n2):
    calculation(n1, n2,lambda a,b:a+b)

def sub(n1, n2):
    calculation(n1, n2,lambda a,b:a-b)

def mult(n1, n2):
    calculation(n1, n2,lambda a,b:a*b)

def div(n1, n2):
    calculation(n1, n2,lambda a,b:a/b)

def exp(n1, n2):
    calculation(n1, n2,lambda a,b:a**b)                                 

def procent(n1, n2):
    calculation(n1, n2,lambda a,b:a%b)         


def mainmenu():
    print("\ndo you want to clean Previous calculation menu?: yes/no?")
    time.sleep(1)
    clear_previous_calc = input("choose: ").strip().lower()         #cl_sl stands for clear selection
    if clear_previous_calc == "yes":                                #if yes, before it input gets converted into small case to make it work
        prev_calc.clear()                                  #clears list
        print("\nMenu cleaned")
        
    else:
        print("\nok not cleaning")
        

while True:
    time.sleep(1)
    print("\n your previous calculation is:", prev_calc)
    print("\n Choose a option: +, -, *, /, **, %, exit, menu")
   

    selection = (input("\nEnter option: ")).lower()                 #asks user to input if he types string it gives error and user tries again

    
    if selection == "exit":                             #checks user selection
        break                                      #exits
    elif selection == "menu":                      # Menu logic, if user select 8 he can use menu
       mainmenu()         #calls main menu
       continue  #continues code execution after func is done
    elif selection not in ("+, -, *, /, **, %, exit, menu"):         #catches selection outside options
        print("\nInvalid input! Choose options.")            
        continue                                                     #selection and pasing numbers into vars

    try:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))                 #try and except i done with AI help to prevent string input
    except ValueError:
        time.sleep(1)
        print("\n ERROR: numbers only!")
        continue

    if selection == "+":
        (add(n1, n2))
    elif selection == "-":
        sub(n1, n2)
    elif selection == "*":                                  #checks for user input
        mult(n1, n2)
    elif selection == "/":
        if n2 == 0:
            print("ERROR: cannot divide by zero!")
            continue
        div(n1, n2)        
    elif selection == "**":
        exp(n1, n2)
    elif selection == "%":
        procent(n1, n2)    
    else:
        print("Invalid input")

