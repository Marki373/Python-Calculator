import time

def add(n1, n2):
    return n1 + n2 

def sub(n1, n2):
    return n1 - n2 
                                        #Functions for calculation, they return result to if and elif 
def mult(n1, n2):                                   
    return n1 * n2 

def div(n1, n2):
    return n1 / n2                     #division func

def exp(n1, n2):
    return n1 ** n2

while True:
    time.sleep(1)
    print("\n Choose a option: 1, 2, 3, 4, 5, 6 │ 1 = addition, 2 = substraction, 3 = multiplication, 4 = divide, 5 = exponentiation, 6 = Exit", )
   
    try:
        selection = int(input("Enter option: "))                 #asks user to input if he types string it gives error and user tries again
    except ValueError:  
       time.sleep(1)                                         #try and except i done with AI help to prevent string input
       print("\nNumbers only!")
       continue
    
    if selection == 6:                             #checks that user wants to exit and if 5 selection it does it
        break        
    elif selection not in (1, 2, 3, 4, 5):         #catches selection outside range of 1-4
        print("\nInvalid input! Choose 1–6.")
        continue                                                     #selection and pasing numbers into vars

    try:
        n1 = int(input("Enter first number: "))
        n2 = int(input("Enter second number: "))                 #try and except i done with AI help to prevent string input
    except ValueError:
        time.sleep(1)
        print("ERROR numbers only!")
        continue

    if selection == 1:
        print(n1, "+", n2, "=", add(n1, n2))

    elif selection == 2:
        print(n1, "+", n2, "=", sub(n1, n2))
    elif selection == 3:                                  #checks for user input
        print(n1, "+", n2, "=", mult(n1, n2))
    elif selection == 4:
        print(n1, "+", n2, "=", div(n1, n2))
    elif selection == 5:
        print(n1, "**", n2, "=", exp(n1, n2))    
    else:
        print("Invalid input")