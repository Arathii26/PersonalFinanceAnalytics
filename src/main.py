from datetime import datetime
import matplotlib.pyplot as plt


def show_menu():
    print("\n=================================")
    print(" Personal Finance Analytics ")
    print("=================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Category Analysis")
    print("5. Show Pie Chart")
    print("6. Show Bar Chart")
    print("7. Exit")

def add_expense():
    while True:
        amount = input("Enter amount: ")

        try:
            amount = float(amount)
            break

        except ValueError:
            print("Please enter a valid number.")

    category = input("Enter category: ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open("data/expenses.csv", "a") as file:
        file.write(f"{amount},{category},{date}\n")

    print("\nExpense Added Successfully!")

def view_expenses():
    print("\n===== All Expenses =====")
    print(f"{'Amount':<10} {'Category':<15} {'Date':<12}")
    print("-" * 40)

    with open("data/expenses.csv", "r") as file:
        data = file.readlines()

        for expense in data[1:]:
            amount, category, date = expense.strip().split(",")

            print(f"{amount:<10} {category:<15} {date:<12}")
def total_spending():
    total =0

    with open("data/expenses.csv","r") as file:
        data = file.readlines()

        for expense in data[1:]:
            amount,category,date=expense.strip().split(",")

            total+=float(amount)

    print(f"\nTotal Spending: ₹{total}")

def get_category_totals():
    categories = {}

    with open("data/expenses.csv", "r") as file:
        data = file.readlines()

        for expense in data[1:]:
            amount, category, date = expense.strip().split(",")

            amount = float(amount)

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    return categories

def category_analysis():
    categories = get_category_totals()

    print("\n===== Category Analysis =====")

    for category, amount in categories.items():
        print(f"{category:<15} : ₹{amount}")

def show_pie_chart():
    categories = get_category_totals()

    labels = categories.keys()
    amounts = categories.values()

    plt.pie(amounts, labels=labels, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

def show_bar_chart():
    categories = get_category_totals()

    plt.bar(categories.keys(), categories.values())

    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")

    plt.show()

while True:  
    show_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice =="4":
        category_analysis()

    elif choice =="5":
        show_pie_chart()

    elif choice =="6":
        show_bar_chart()

    elif choice == "7":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Try again.")
