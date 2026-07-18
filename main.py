import argparse

from database import initialize_database,add_expense,list_expenses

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

if __name__ == "__main__":
    main()