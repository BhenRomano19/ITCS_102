# menu of the basics coding in python

name = input("Enter your name :")
print("Hello",name,"!")
question = input("Are you ready to learn the basics of python? (yes/no) :")
if question == "yes":
    print("Great! Let's get started.")
    print("\n------------------------------------")
    print("WELCOME TO PYTHON BASICS MENU")
    print("\n------------------------------------")
elif question == "no":
    print("No worries! Take your time and come back when you're ready.")
    exit()
    
def main():
    while True:
        print("\n------------------------------------")
        print("\tPYTHON BASICS MENU")
        print("\n------------------------------------")
        print("1. Basic Printing ")
        print("2. Variables ")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists and Dictionaries")
        print("7. Functions")
        print("8. Exit System")
        print("\n====================================")

        choice = int(input("select a topic ======>"))

        if choice == 1:
            print_Menu()
        elif choice == 2:
            variable_Menu()
        elif choice == 3:
            operators_Menu()
        elif choice == 4:
            conditionals_Menu()
        elif choice == 5:
            loops_Menu()
        elif choice == 6:
            list_and_dictionaries_Menu()
        elif choice == 7:
            functions_Menu()
        elif choice == 8:
            print("Thank you for using the Python Basics Menu!")
            break
        else:
            print("Invalid choice. Please try again.")

# menu for each topic
def print_Menu():
    while True:
        print("\n------------------------------------")
        print("\n=======Basic Printing========")
        print("1. SIMPLE PRINTING")
        print("2. PRINTING WITH STRING AND ESCAPE SEQUENCES")
        print("3. Back To Menu ")
        print("\n------------------------------------")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("OUTPUT:")
            print ("\tHello World")
            print("\tName")
            print("\tPython")
            print("\n INPUT:")
            print("\tprint(\"Hello World\")")
            print("\tprint(\"Name\")")
            print("\tprint(\"Python\")")

        elif choice == 2:
            print(" A sequence is an ordered set of things. In Python, an escape\n" \
            "sequence is a special combination of characters inside text, starting\n" \
            "with a backslash (\\).")
            print("\nOUTPUT:")
            print("\tHello World\n\tName\n\tPython")
            print("\n INPUT:")
            print("\tprint(\"Hello World\\nName\\nPython\")")  

            print("STRING")
            print("\nINPUT:")
            print("string1 = \"Hello World\"")
            print("string2 = \"hello\"")
            print("string3 = \"Python\"")
            print("print(string1 + string2 + string3)")
            print("\nOUTPUT:")
            string1 = "Hello World"
            string2 = "hello"
            string3 = "Python"
            print(string1 + string2 + string3)
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")

def variable_Menu():
    while True:
        print("\n------------------------------------")
        print("\n=======Variables========")
        print("1. PLUS AND CONECTION OF PRINTING WITH VARIABLES")
        print("2. EXPLANATION OF VARIABLES")
        print("3. Back To Menu ")
        print("\n------------------------------------")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("This is the plus and connection of printing with variables")
            n1= int(input("Enter first number: "))
            n2= int(input("Enter second number: "))
            result = n1 + n2
            print("The sum of ",n1," and ",n2," is ",result)
        elif choice == 2:
            print("n1 = int(input(\"Enter first number: \"))")
            print("n2 = int(input(\"Enter second number: \"))")
            print("result = n1 + n2")
            print("print(\"The sum of \",n1,\" and \",n2,\" is \",result)")
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")

def operators_Menu():
    while True:
        print("\n------------------------------------")
        print("\n=======Operators========")
        print("1. ARITHMETIC OPERATORS")
        print("2. COMPARISON OPERATORS")
        print("3. LOGICAL OPERATORS")
        print("4. Back To Menu ")
        print("\n------------------------------------")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("This is the arithmetic operators")
            n1= int(input("Enter first number: "))
            n2= int(input("Enter second number: "))
            print("Addition: ",n1 + n2)
            print("Subtraction: ",n1 - n2)
            print("Multiplication: ",n1 * n2)
            print("Division: ",n1 / n2)
            print("Modulus: ",n1 % n2)
            print("Exponent: ",n1 ** n2)
            print("Floor Division: ",n1 // n2)
            print("\n--------------------------------------------")
            print("\n + adds")
            print(" - subtracts")
            print(" * multiplies")
            print(" / divides")
            print(" % ""gives the remainder")
            print(" ** raises to a power")
            print(" // divides and drops the decimal")
        elif choice == 2:
            print("\nThis is the comparison operators")
            n1= int(input("Enter first number: "))
            n2= int(input("Enter second number: "))
            print("Equal: ",n1 == n2)
            print("Not Equal: ",n1 != n2)
            print("Greater Than: ",n1 > n2)
            print("Less Than: ",n1 < n2)
            print("Greater Than or Equal To: ",n1 >= n2)
            print("Less Than or Equal To: ",n1 <= n2)
            print("\n--------------------------------------------")
            print("\n == checks if two values are equal")
            print(" != checks if two values are not equal")
            print(" > checks if the first value is greater than the second")
            print(" < checks if the first value is less than the second")
            print(" >= checks if the first value is greater than or equal to the second")
            print(" <= checks if the first value is less than or equal to the second")
            print("\n Comparison means checking how two values relate.\n" \
            "Python gives True if the comparison is correct, or False if it isn’t.")

        elif choice == 3:
            print("\nThis is the logical operators")
            n1= int(input("Enter first number: "))
            n2= int(input("Enter second number: "))
            print("Logical AND: ",n1 > 0 and n2 > 0)
            print("Logical OR: ",n1 > 0 or n2 > 0)
            print("Logical NOT: ",not(n1 > 0))
            print("\n--------------------------------------------")
            print("\nLogical operators combine or reverse conditions.\n" \
            " They give True or False.")
            print("and: both conditions must be true.")
            print("or: at least one condition must be true.")
            print("not: reverses the result. ")
        elif choice == 4:
            break
        else:
            print("Invalid choice. Please try again.")

def conditionals_Menu():
    while True:
        print("\n -------------------------------------")
        print("\n=======Conditionals========")
        print("1. CONDITIONAL DEFENITION")
        print("2. CONDITIONAL EXAMPLE")
        print("3. BACK TO MAIN MENU")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("The if elif statement is used for testing multiple condition.\n" \
            " The in operator checks if the value of the variable is in the list of values.\n" \
            " The range() function is use to specify range of values.\n" \
            " You can also use logical operators and, or, and not in creating condition.")
            print("A conditional statement checks whether something is true or false,\n" \
            " then chooses which code to run. In Python, if and else are used for this.")
        elif choice == 2:
            print("This is the conditional example")            
            name = input("Enter your name ==>")
            age = int(input("Enter your age ==>"))

            if age >= 60 and age <= 150:
                print ("senior")
            elif age >= 49 and age <= 59:
                print("advance adult")
            elif age >= 30 and  age <= 48:
                print("adult")
            elif age >= 20 and age <=29:
                print("early adulthood")
            elif age >= 13 and age <= 19:
                print("teeneger")
            elif age >= 6 and age <= 12:
                print("kid")
            elif age >= 1 and age <= 5:
                print("infant")
            else: 
                print("INVALID")
            print("\n--------------------------------------------")
            print("=====INPUT=====")
            print("name = input(\"Enter your name ==> \")")
            print("age = int(input(\"Enter your age ==>\"))")
            print("if age >= 60 and age <= 150:")
            print("\tprint (\"senior\")")
            print("elif age >= 49 and age <= 59:")
            print("\tprint(\"advance adult\")")
            print("elif age >= 30 and  age <= 48:")
            print("\tprint(\"adult\")")
            print("elif age >= 20 and age <=29:")
            print("\tprint(\"early adulthood\")")
            print("elif age >= 13 and age <= 19:")
            print("\tprint(\"teeneger\")")
            print("elif age >= 6 and age <= 12:")       
            print("\tprint(\"kid\")")
            print("elif age >= 1 and age <= 5:")
            print("\tprint(\"infant\")")
            print("else:")
            print("\tprint(\"INVALID\")")
        elif choice == 3:
            break 

def loops_Menu(): 
    while True: 
        print("\n -------------------------------------")
        print("\n=======Loops========")
        print("1. FOR LOOP")
        print("2. WHILE LOOP")
        print("3.Back To Menu ")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("A for loop repeats code for each item or a set number of times.")
            print("This is the for loop example")
            print("OUTPUT:")
            for i in range(5):
                print("Hello World")
            print("\nINPUT:")
            print("for i in range(5):")
            print("\tprint(\"Hello World\")")
        elif choice == 2:
            print("A while loop repeats code as long as a condition is true.")
            print("This is the while loop example")
            print("OUTPUT:")
            count = 0
            while count < 5:
                print("Hello World")
                count += 1
            print("\nINPUT:")
            print("count = 0")
            print("while count < 5:")
            print("\tprint(\"Hello World\")")
            print("\tcount += 1")
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")

def list_and_dictionaries_Menu():
    while True:
        print("\n-------------------------------------")
        print("\n=======Lists and Dictionaries========")
        print("1. LISTS")
        print("2. DICTIONARIES")
        print("3. Methods")
        print("4. Back To Menu ")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("A list is an ordered collection. In other programming language you\n" \
            " known it as array but with added funcionality.A list is defined by assigning\n" \
            " an open and close bracket [] to an identifier. To create a list with initial\n" \
            " values,place the value separate by a comma (,) in the open and close\n" \
            "bracket. You can use the len() function to determinethe size of the list.")
            print("\nOUTPUT:")
            fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
            print(fruits)
            fruits.append("orange")
            fruits.append("grape")
            print(fruits)
            print(fruits[0])
            print(fruits[1])
            print(fruits[0:3])
            print("\nINPUT:")
            print("fruits = [\"apple\", \"banana\", \"cherry\", \"kiwi\", \"mango\"]")
            print("print(fruits)")
            print("fruits.append(\"orange\")")
            print("fruits.append(\"grape\")")
            print("print(fruits)")
            print("print(fruits[0])")
            print("print(fruits[1])")
            print("print(fruits[0:3])")
        elif choice == 2:
            print("A dictionary is a collection which is unordered, changeable and indexed.\n " \
            "In Python dictionaries are written with curly brackets, and they have keys and\n" \
            " values. A dictionary is similar to a list but each element is being access by\n" \
            " a unique key instead of an index number. The following code demonstrate how to\n" \
            " declare a dictionary.")
            print("\nOUTPUT:")
            food={"andoy":"burger", "rosario": "fries", "nokma":"chiken", "sarap":"steak", "hat": "hatdog", "pao":"siopao"}

            print(food[3])
            print(food["pao"])
            for x,y in food.items():
                print("key ==>",x, "values ==>",y)
            print("\nINPUT:")
            print("food={\"andoy\":\"burger\", \"rosario\": \"fries\", \"nokma\":\"chiken\", \"sarap\":\"steak\", \"hat\": \"hatdog\", \"pao\":\"siopao\"}")
            print("print(food[3])")
            print("print(food[\"pao\"])")
            print("for x,y in food.items():")
            print("\tprint(\"key ==>\",x, \"values ==>\",y)")
        elif choice == 3:
            print("This is the metods of lists and dictionaries")
            print("append() - adds an item to the end of a list")
            print("insert() - adds an item at a chosen position")
            print("remove() - removes a chosen item")
            print("pop() - removes and returns an item")
            print("sort() - arranges list items in order")
            print("reverse() - reverses the list order")
            print("count() - counts how many times an item appears")
            print("index() - finds an item's position in the list")

            print("get() - finds a value using its key")
            print("keys() - shows all dictionary keys")
            print("values() - shows all dictionary values")
            print("items() - shows all key-value pairs")
        elif choice == 4:
            break
        else:
            print("Invalid choice. Please try again.")

def functions_Menu():
    while True:
        print("\n-------------------------------------")
        print("\n=======Functions========")
        print("1. FUNCTION ")
        print("2. FUNCTION RETURN")
        print("3. Back To Menu ")

        choice = int(input("Select a topic ======>"))

        if choice == 1:
            print("Function - a reusable block of code.")
            print("This is the function example")
            print("\nOUTPUT:")  
            def say_hello():
                print("Hello, World!")
            say_hello()
            print("\nINPUT:")
            print("def say_hello():")   
            print("\tprint(\"Hello, World!\")")
            print("say_hello()")
        elif choice == 2:
            print("return - sends a result back from a function.")
            print("This is the function return example")
            print("\nOUTPUT:")
            def add_tax(price):
                return price + 5
            total = add_tax(20)
            print("Total price:", total)
            print("\nINPUT:")
            print("def add_tax(price):")
            print("\treturn price + 5")
            print("total = add_tax(20)")
            print("print(\"Total price:\", total)")
        elif choice == 3:
            break
        else:
            print("Invalid choice. Please try again.")

main()