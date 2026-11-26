import time

prev_calc = []   #stored previous calculation, it stores what user calulated before and prints it out that he can see what he used


def add(n1, n2):
    res = n1 + n2
    prev_calc.append(res)
    return res 

def sub(n1, n2):
    res = n1 - n2
    prev_calc.append(res)
    return res 
                                        #Functions for calculation, they return result to if and elif 
def mult(n1, n2):                                   
    res = n1 * n2
    prev_calc.append(res)
    return res

def div(n1, n2):
    res = n1 / n2                     #division func
    prev_calc.append(res)
    return res

def exp(n1, n2):
    res = n1 ** n2
    prev_calc.append(res)
    return res

def procent(n1, n2):
    res = n1 * n2 / 100 
    prev_calc.append(res)
    return res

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
    print("\n Choose a option: 1, 2, 3, 4, 5, 6 │ 1 = addition, 2 = substraction, 3 = multiplication, 4 = divide, 5 = exponentiation, 6 = Procent", "7 = exit", "8 = menu")
   
    try:
        time.sleep(1)
        selection = int(input("\nEnter option: "))                 #asks user to input if he types string it gives error and user tries again
    except ValueError:  
       time.sleep(1)                                         #try and except i done with AI help to prevent string input
       print("\nNumbers only!")
       continue
    
    if selection == 7:                             #checks that user wants to exit and if 5 selection it does it
        break
    elif selection == 8:                      # Menu logic, if user select 8 he can use menu
       mainmenu()         #calls main menu
       continue
    elif selection not in (1, 2, 3, 4, 5, 6):         #catches selection outside range of 1-4
        print("\nInvalid input! Choose 1–8.")
        continue                                                     #selection and pasing numbers into vars

    try:
        n1 = float(input("Enter first number: "))
        n2 = float(input("Enter second number: "))                 #try and except i done with AI help to prevent string input
    except ValueError:
        time.sleep(1)
        print("\n ERROR: numbers only!")
        continue

    if selection == 1:
        print(n1, "+", n2, "=", add(n1, n2))
    elif selection == 2:
        print(n1, "-", n2, "=", sub(n1, n2))
    elif selection == 3:                                  #checks for user input
        print(n1, "*", n2, "=", mult(n1, n2))
    elif selection == 4:
        if n2 == 0:
            print("ERROR: cannot divide by zero!")
            continue
        print(n1, "/", n2, "=", div(n1, n2))        
    elif selection == 5:
        print(n1, "**", n2, "=", exp(n1, n2))
    elif selection == 6:
        print(n1, "%", n2, "=", procent(n1, n2))    
    else:
        print("Invalid input")

