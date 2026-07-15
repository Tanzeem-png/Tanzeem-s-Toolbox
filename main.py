def line():
    print("=" * 40)

def menu_name():
    line()
    print("      Tanzeem's Toolbox")
    line()

def profile(name, age, country, goal):
    print()
    line()
    print("Name : ", name )
    print()
    print("Age : ", age)
    print()
    print("country : ", country)
    print()
    print("Goal : ", goal)
    print()
def whole():
    menu_name()
    print()
    print() 
    print("y = Yes , n = No")
    print()
    print()
    print("1.Profile")
    print()
    print()
    print("2.Calculator")
    print()
    print()
    print("3.Exit")
    print()
    print()

  

    choice =input("Choose A Action : ")
    print()
    print()
    if choice=="1":
        profile("Tanzeem" , 18 , "Bangladesh" , "Get Rich")
        print()
        back = input("Wanna Get Back To Main Menu?  ")
        if back == "y":
            whole()
        else:
            print("Invalid Request")
            print()
            whole()

    elif choice=="2":
        calculator()
        opt =input("Do You Want To Use My Calculator Again?(y/n)  " )
        while opt == "y":
            calculator()
            opt = input("Do You Want To Use My Calculator Again?(y/n)  " )
        if opt == "n":
            whole()   
        else:
            print("Invalid Request")
            whole()
       
    
    
    elif choice == "3":
        print("Thank's for Using My Programme ") 
            
    else:
        print("Invalid Request")
        whole()
def calculator():
    line = ("*" * 40)
    print(line)
    course= ("             MINI CALCULATOR ")
    print(course)
    print(line)
    print()
    print()


    first = input("give me ur 1st number : ")
    second = input("give me ur second number : ")
    print()
    print()
    print("1 = +")
    print("2 = -")
    print("3 = *")
    print("4 = /")

    choise = input("choose a operation ")

    print()
    print()

    if choise == "1":
        sum = float(first) + float(second)
        print("First Number = ",first)
        print("Second Number = ",second)
        print("            + ")
        print(line)
        print("result    =  ", sum)
    elif choise == "2":
        sum = float(first) - float(second)
        print("First Number = ",first)
        print("Second Number = ",second)
        print("             - ")
        print(line)
        print("result    =  ", sum)
    elif choise == "3":
        sum = float(first) * float(second)
        print("First Number = ",first)
        print("Second Number = ",second)
        print("              * ")
        print(line)
        print("result    =  ", sum)
    elif choise == "4":
        sum = float(first) /float(second)
        print("First Number = ",first)
        print("Second Number = ",second)
        print("               / ")
        print(line)
        print("result    =  ", sum)
    else:
        print("go away Uneducated boi")
    print()
    print()
    print("Thanks for not using your brain.....We know its empty")







admin = input("What's your name? ")
while admin != "Tanzeem":
    print("You'r Not The Admin")
    admin = input("Try Again : ")
print("Welcome Sir!")
print()
print()    
whole()

        















