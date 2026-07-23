# Expense Tracker Project

expenses = [] # list of dictionary expenses

name = input("Hey User Please Enter Your Name : ")
print(f"Welcome to Expense Tracker! , Dear {name}")
print("Track your daily expenses easily.")
print("Let's get started...\n")

money = float(input("Total Money You Have Before Any Expense :"))
menu = int(input("<- For Menu Press 1 -> : "))

while True:
    print("Choose an option")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Amount of Expense")
    print("4. Exit..!")
    
    choise = int(input("Please Enter Your Choice By Number : "))

    # Adding Expenses of user 
    if (choise == 1):
        print("\nPlease enter detail's !!")
        date = input("Enter Date Of Expense -> ")
        category = input("Enter Category Of Expense (like- Movie,Debt payment) -> ")
        amount = float(input("Amount of expense spend -> "))
        
        expense = {
            "Date" : date,
            "Category" : category,
            "Amount" : amount
            }
        expenses.append(expense)
        more = input("You Want to Add More Expense (Y / N ) : ")

        while more.upper()== "Y":
            date = (input("Enter Date Of Expense -> "))
            category = input("Enter Category Of Expense (like- Movie,Debt payment) -> ")
            amount = float(input("Amount of expense spend -> "))
        
            expense = {
            "Date" : date,
            "Category" : category,
            "Amount" : amount
            }
            break
        expenses.append(expense)
            
    
    # showing the Expenses to User
    elif (choise==2):
        if (expenses == []):
            print("< No Expense you done >")

        else:
            print("Here is YOur Expenses :")
            count = 1
            for e in expenses:
                print(f"Expense {count} -> Date Of Expense - {e["Date"]} , Category Of Expense - {e["Category"]} , Amount Of Expense - {e["Amount"]} ")
                count +=1

    # Calculating the total expense of user
    elif (choise==3):
        total = 0
        for i in expenses:
            total = total + i["Amount"]

        print("Total Expense :",total)
        print("Total Money You Have After Expense :",money-total)

    # User Complete their Track
    elif (choise==4):
        print("Thank You For Using Expense Track")
        break
    
    # By mistake user enter wrong choise
    else:
        print("You enter an wrong choise: TRY AGAIN !!")

