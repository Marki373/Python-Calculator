import time

prev_calc = []   #stored previous calculation, it stores what user calulated before and prints it out that he can see what he used

def calculation(n1, n2, operation,opr_symbol):
    res = operation(n1,n2)         # res it has variable inside operation and 2 numbers that user passes in
    func_input = (input("\n do you want to use your previous calc? yes/no: ")).lower()  #forces input into lower()
    if func_input == "no":  #if user types no it just apppend and passes to list and shows calc and then returns it 
        prev_calc.append(res)  # append to list
        print("your calcultion is", n1, opr_symbol, n2, "=", res)
        return res #return back
    elif func_input == "yes":   #if yes
        if not prev_calc: #if empty list
            print("\nError empty list") #print empty list
            time.sleep(1) #wait
            return #return back to main
        Last_calc_item = prev_calc[-1] #pulls last item list
        res = operation(res, Last_calc_item) #deepending on operation it affects result + last_calc
        print("your calcultion is", n1, opr_symbol, n2, "=", res) #prints calcultion
        time.sleep(2)        #sleep for 2s
        prev_calc.append(res) #appends to list
        return res    #return
    else:  #invalid input
        print("invalid input")
        return  

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def modulo(a, b):
    return a % b


def mainmenu(): #Main menu for cleaning prev_calc list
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
    elif selection not in ("+", "-", "*", "/", "**", "%", "exit", "menu"):         #catches selection outside options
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
        calculation(n1, n2, operation=add, opr_symbol="+")   #i used ai to help me to pass it into calculation()
    elif selection == "-":
        calculation(n1, n2, operation=subtract, opr_symbol="-")
    elif selection == "*":                                  #checks for user input
        calculation(n1, n2, operation=multiply, opr_symbol="*")
    elif selection == "/":
        if n2 == 0:
            print("ERROR: cannot divide by zero!")
            continue
        calculation(n1, n2, operation=divide, opr_symbol="/")        
    elif selection == "**":
        calculation(n1, n2, operation=power, opr_symbol="**")
    elif selection == "%":
        if n2 == 0:
            print("ERROR: cannot divide by zero!")
            continue
        calculation(n1, n2, operation=modulo, opr_symbol="%")    
    else:
        print("Invalid input")
