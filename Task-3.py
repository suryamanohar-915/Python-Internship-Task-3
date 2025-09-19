import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"

def add_expense():
    """Take user input and add a new expense with category to the CSV file."""
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, Shopping, etc.): ").strip().capitalize()
    description = input("Enter description: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    file_exists = os.path.isfile(FILENAME)
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Category", "Description", "Amount"])
        writer.writerow([date, category, description, amount])
    print("✅ Expense added successfully!\n")

def view_expenses():
    """Display all saved expenses."""
    if not os.path.isfile(FILENAME):
        print("No expenses recorded yet!\n")
        return

    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        expenses = list(reader)

    if len(expenses) <= 1:
        print("No expenses recorded yet!\n")
        return

    print("\n📋 All Expenses:")
    for row in expenses:
        print("\t".join(row))
    print()

def search_by_category():
    """Search and display expenses by category."""
    if not os.path.isfile(FILENAME):
        print("No expenses recorded yet!\n")
        return

    category = input("Enter category to search: ").strip().capitalize()
    found = False

    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        print(f"\n🔎 Expenses in Category: {category}")
        for row in reader:
            if row["Category"] == category:
                print(f"{row['Date']}\t{row['Category']}\t{row['Description']}\t{row['Amount']}")
                found = True

    if not found:
        print("No expenses found in this category.\n")

def total_by_category():
    """Calculate and display total spent per category."""
    if not os.path.isfile(FILENAME):
        print("No expenses recorded yet!\n")
        return

    totals = {}
    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = row["Category"]
            totals[category] = totals.get(category, 0) + float(row["Amount"])

    print("\n💰 Total Spent per Category:")
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")
    print()

def monthly_total():
    """Calculate and display total spending by month."""
    if not os.path.isfile(FILENAME):
        print("No expenses recorded yet!\n")
        return

    monthly_totals = {}
    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                date = datetime.strptime(row["Date"], "%Y-%m-%d")
                month_key = date.strftime("%Y-%m")  # Example: 2025-09
                monthly_totals[month_key] = monthly_totals.get(month_key, 0) + float(row["Amount"])
            except ValueError:
                pass  # skip invalid dates

    print("\n📅 Monthly Totals:")
    for month, total in monthly_totals.items():
        print(f"{month}: {total:.2f}")
    print()

def main():
    """Main menu loop for the expense tracker."""
    while True:
        print("=== Expense Tracker 2.0 ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Total Spent per Category")
        print("5. Monthly Total Spending")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            total_by_category()
        elif choice == "5":
            monthly_total()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
