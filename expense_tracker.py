import csv
import os
from datetime import datetime
from typing import List, Dict, Optional


DATA_FILE = "expenses.csv"
FIELDNAMES = ["id", "date", "category", "description", "amount"]


def ensure_data_file_exists() -> None:
    """Create the CSV file with headers if it doesn't exist."""
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
                writer.writeheader()
        except OSError as error:
            print(f"Error creating data file: {error}")


def load_expenses() -> List[Dict[str, str]]:
    """Load all expenses from the CSV file."""
    ensure_data_file_exists()
    expenses: List[Dict[str, str]] = []
    try:
        with open(DATA_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if set(row.keys()) >= set(FIELDNAMES):
                    expenses.append(row)
    except OSError as error:
        print(f"Error reading data file: {error}")
    return expenses


def get_next_id(expenses: Optional[List[Dict[str, str]]] = None) -> int:
    """Compute the next incremental id based on current data."""
    if expenses is None:
        expenses = load_expenses()
    max_id = 0
    for item in expenses:
        try:
            value = int(item.get("id", 0))
            if value > max_id:
                max_id = value
        except (TypeError, ValueError):
            continue
    return max_id + 1


def append_expense_row(row: Dict[str, str]) -> None:
    """Append a single expense row to the CSV with immediate persistence."""
    ensure_data_file_exists()
    try:
        with open(DATA_FILE, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writerow(row)
    except OSError as error:
        print(f"Error writing to data file: {error}")


def add_expense() -> None:
    """Prompt user for expense details, validate, and save immediately."""
    print("\nAdd New Expense")
    date_value = prompt_for_date("Enter date (YYYY-MM-DD): ")
    category_value = prompt_non_empty("Enter category: ")
    description_value = input("Enter description (optional): ").strip()
    amount_value = prompt_for_amount("Enter amount: ")

    new_id = get_next_id()
    row = {
        "id": str(new_id),
        "date": date_value,
        "category": category_value,
        "description": description_value,
        "amount": f"{amount_value:.2f}",
    }
    append_expense_row(row)
    print("Expense added successfully.")


def view_expenses() -> None:
    """Display all expenses in a tabular format."""
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses found.")
        return
    print("\nAll Expenses:")
    print_table(expenses, headers=["ID", "Date", "Category", "Description", "Amount"], keys=FIELDNAMES)


def search_expenses() -> None:
    """Search expenses by category or date (YYYY-MM-DD)."""
    print("\nSearch Expenses")
    print("1) By Category")
    print("2) By Date (YYYY-MM-DD)")
    choice = input("Choose an option (1-2): ").strip()

    expenses = load_expenses()
    if not expenses:
        print("No expenses to search.")
        return

    results: List[Dict[str, str]] = []

    if choice == "1":
        term = input("Enter category to search: ").strip().lower()
        results = [e for e in expenses if e.get("category", "").strip().lower() == term]
    elif choice == "2":
        date_term = prompt_for_date("Enter date (YYYY-MM-DD): ")
        results = [e for e in expenses if e.get("date", "") == date_term]
    else:
        print("Invalid option.")
        return

    if not results:
        print("No matching expenses found.")
        return

    print("\nSearch Results:")
    print_table(results, headers=["ID", "Date", "Category", "Description", "Amount"], keys=FIELDNAMES)


def total_expenses() -> None:
    """Calculate and display the total of all expense amounts."""
    expenses = load_expenses()
    total = 0.0
    for item in expenses:
        try:
            total += float(item.get("amount", 0) or 0)
        except (TypeError, ValueError):
            continue
    print(f"\nTotal Expenses: {total:.2f}")


def delete_expense() -> None:
    """Delete an expense by ID or by index as shown in the list."""
    expenses = load_expenses()
    if not expenses:
        print("No expenses to delete.")
        return

    print("\nDelete Expense")
    print_table(expenses, headers=["#", "ID", "Date", "Category", "Description", "Amount"], keys=["index"] + FIELDNAMES)

    print("\nChoose deletion method:")
    print("1) By ID")
    print("2) By index shown in table (# column)")
    method = input("Choose an option (1-2): ").strip()

    target_index: Optional[int] = None

    if method == "1":
        id_text = input("Enter ID to delete: ").strip()
        for i, item in enumerate(expenses):
            if item.get("id") == id_text:
                target_index = i
                break
        if target_index is None:
            print("ID not found.")
            return
    elif method == "2":
        try:
            index_text = input("Enter index (#) to delete: ").strip()
            idx = int(index_text)
            if idx < 1 or idx > len(expenses):
                print("Index out of range.")
                return
            target_index = idx - 1
        except ValueError:
            print("Invalid index.")
            return
    else:
        print("Invalid option.")
        return

    try:
        del expenses[target_index]
    except Exception as error:
        print(f"Error deleting expense: {error}")
        return

    try:
        with open(DATA_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            for row in expenses:
                writer.writerow(row)
        print("Expense deleted.")
    except OSError as error:
        print(f"Error writing data file: {error}")


def prompt_non_empty(message: str) -> str:
    """Prompt until a non-empty string is entered."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def prompt_for_date(message: str) -> str:
    """Prompt for a date in YYYY-MM-DD format and validate."""
    while True:
        text = input(message).strip()
        try:
            parsed = datetime.strptime(text, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Expected YYYY-MM-DD.")


def prompt_for_amount(message: str) -> float:
    """Prompt for a positive numeric amount."""
    while True:
        text = input(message).strip()
        try:
            value = float(text)
            if value < 0:
                print("Amount must be non-negative.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please enter a numeric amount.")


def print_table(rows: List[Dict[str, str]], headers: List[str], keys: List[str]) -> None:
    """Print a basic table for a list of dictionaries."""
    display_rows: List[List[str]] = []
    for index, row in enumerate(rows, start=1):
        values: List[str] = []
        for key in keys:
            if key == "index":
                values.append(str(index))
            else:
                values.append(str(row.get(key, "")))
        display_rows.append(values)

    col_widths: List[int] = []
    for col in range(len(headers)):
        header_width = len(headers[col])
        cell_width = max((len(r[col]) for r in display_rows), default=0)
        col_widths.append(max(header_width, cell_width))

    header_line = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    sep_line = "-+-".join("-" * w for w in col_widths)
    print(header_line)
    print(sep_line)
    for r in display_rows:
        print(" | ".join(r[i].ljust(col_widths[i]) for i in range(len(headers))))


def main_menu() -> None:
    """Main CLI menu loop."""
    ensure_data_file_exists()
    while True:
        print("\nExpense Tracker")
        print("1) Add new expense")
        print("2) View all expenses")
        print("3) Search expenses")
        print("4) View total expenses")
        print("5) Delete an expense")
        print("6) Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            total_expenses()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")


if __name__ == "__main__":
    main_menu()


