import argparse

from database import *

def main():
    initialize_database()

    parser = argparse.ArgumentParser(
        description="Expense Tracker CLI"
    )

    parser.add_argument(
        "command",
        help="Command to execute"
    )

    parser.add_argument(
        "--description",
        help="Expense description"
    )

    parser.add_argument(
        "--amount",
        type=float,
        help="Expense amount"
    )

    parser.add_argument(
    "--id",
    type=int,
    help="Expense ID"
    )

    args = parser.parse_args()

    if args.command == "add":
        if args.description and args.amount:
            add_expense(args.description,args.amount)
            print("Expense added successfully")

    if args.command == "list":
        data = list_expenses()
        print("ID | Date                | Description          | Amount")
        for row in data:
            print(f"{row[0]}  | {row[1]} | {row[2]}          | {row[3]}")

    if args.command =="delete":
        if exists_expense(args.id):
            delete_expense(args.id)
            print("Expense deleted successfully")
        else:
            print("Expense ID does not exist")

    if args.command == "update":
        if args.id and exists_expense(args.id):
            update_expense(args.id, args.description, args.amount)
            print("Expense updated successfully")
        else:
            print("Expense ID does not exist")

if __name__ == "__main__":
    main()