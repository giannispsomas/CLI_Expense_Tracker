'''
CLI Expense Tracker: a command-line app for keeping track of personal expenses.
Users can add an expense (name, amount, currency, category), view all saved expenses, and delete one by its name.
Every expense is stored in a CSV file (expense_db.csv) and read and written with pandas.
Input is checked for valid amounts, euro or dollar currency, and one of three categories: Food, Entertainment or Misc.
'''
import pandas as pd

# Accepted spellings for the two supported currencies (euro and dollar)
currencies = ["euro", "euros", "€", "eur", "dollars", "dollar", "usd", "$"]

def starting_interface():
    # Prints the welcome banner once, when the program starts
    print("💸  🪙  🤑 ")
    print("Welcome to the CLI Expense Tracker!")


def regular_interface():
    # Prints the main menu with the available options
    print("======================================")
    print("‖ Press A for adding a new expense   ‖")
    print("‖ Press B for viewing all expenses   ‖")
    print("‖ Press C for deleting an expense    ‖")
    print("‖ Press Q to quit                    ‖")
    print("======================================")


def add_expenses(): 
    # Asks the user for the details of a new expense, validates them and saves it to the CSV file
    # Load the existing expenses from the CSV file
    df = pd.read_csv("expense_db.csv")

    # Names already in use, so that duplicates can be rejected
    food_column = df["Food"]
    food_column_names = food_column.values

    # Choosing an expense: keep asking until the name is not already saved
    while True:
        expense = input("Enter an expense: ").lower().strip()
        if expense in food_column_names:
            print("Enter a different name for your expense.")
        else:
            break


    # Choosing an amount: must be a number greater than zero
    while True:
        try:
            amount = float(input("Please enter the amount of that expense: "))
            if amount <= 0:
                print("Please enter an amount that is not zero or negative.")
            else:
                break
        except ValueError:
            print("Please enter a proper amount! Try again!")


    # Choosing a currency: must be one of the accepted spellings in the currencies list
    while True:
        currency = input("Enter the expense's currency: ")
        if currency in currencies:
            break
        else:
            print("We only accept euros or dollars! Choose one of the two!")


    # Choosing a category: the letter A, B or C is converted into the category name
    while True:
        category = input("Please choose a category - A for Food, B for Entertainment, C for Misc.: ").lower().strip()
        if category == "a":
            category = "Food"
            break
        elif category == "b":
            category = "Entertainment"
            break
        elif category == "c":
            category = "Misc."
            break
        else:
            print("Please choose a given category!")

    # Add the new expense as the last row and write the whole table back to the CSV file
    df.loc[len(df)] = [expense, amount, currency, category]
    df.to_csv("expense_db.csv", index=False)
    print("The expense has been saved!\n")


def view_expenses():
    # Reads the CSV file and prints all saved expenses
    df = pd.read_csv("expense_db.csv")
    print(df)


def delete_expense():
    # Shows all expenses, then deletes the one whose name the user types
    df = pd.read_csv("expense_db.csv")
    view_expenses()

    delete_food = input("Which food would you like to delete? ").lower()
    food_column = df["Food"]

    # If the name exists, keep every row except that one and save the result
    if delete_food in food_column.values:
        df = df[food_column != delete_food].reset_index(drop=True)
        df.to_csv("expense_db.csv", index=False)
        print("Your chosen expense is deleted!")
    else:
        print("This food doesn't exist! Choose something else!")
        return 


# Program starts here: show the welcome banner
starting_interface()


# Main menu loop: asks for a choice, runs the matching function, then the program ends.
# An invalid choice repeats the menu.
while True:
    ("\n")
    regular_interface()

    user_choice = input("Please enter one of the above choices: ").lower().strip()
    if user_choice == "a":
        add_expenses()
        break
    elif user_choice == "b":
        view_expenses()
        break
    elif user_choice == "c":
        delete_expense()
        break
    elif user_choice == "q": 
        break
    else:
        print("Choose one of the given choices!")
        print("[a -- b -- c -- q]")


# Goodbye message
print("-------------------------------------")
print("| Thanks for using our application! |")
print("-------------------------------------")