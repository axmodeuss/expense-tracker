import argparse

from database import (
    initialize_database,
    add_expense,
    list_expenses,
    delete_expense,
    update_expense,
    exists_expense,
    summary_expense,
    summary_by_month
)


def main():
    initialize_database()

    parser = argparse.ArgumentParser(
        description="Expense Tracker CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument(
        "--description",
        required=True
    )

    add_parser.add_argument(
        "--amount",
        required=True,
        type=float
    )

    add_parser.add_argument(
        "--category",
        required=True,
        help="Expense category"
    )

    # List
    list_parser = subparsers.add_parser(
        "list",
        help="List expenses"
    )

    list_parser.add_argument(
        "--category",
        help="Filter by category"
    )

    # Delete
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete expense"
    )

    delete_parser.add_argument(
        "--id",
        required=True,
        type=int
    )

    # Update
    update_parser = subparsers.add_parser(
        "update",
        help="Update expense"
    )

    update_parser.add_argument(
        "--id",
        required=True,
        type=int
    )

    update_parser.add_argument(
        "--description"
    )

    update_parser.add_argument(
        "--amount",
        type=float
    )

    # Summary
    summary_parser = subparsers.add_parser(
        "summary",
        help="Show expenses summary"
    )

    summary_parser.add_argument(
        "--month",
        type=int
    )

    args = parser.parse_args()

    if args.command == "add":
        add_expense(
            args.description,
            args.amount,
            args.category
        )
        print("Expense added successfully")

    elif args.command == "list":
        data = list_expenses(args.category)

        print("ID | Date | Description | Category | Amount")

        for row in data:
            print(
                f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}"
            )

    elif args.command == "delete":
        if exists_expense(args.id):
            delete_expense(args.id)
            print("Expense deleted successfully")
        else:
            print("Expense ID does not exist")

    elif args.command == "update":
        if exists_expense(args.id):
            update_expense(
                args.id,
                args.description,
                args.amount
            )
            print("Expense updated successfully")
        else:
            print("Expense ID does not exist")

    elif args.command == "summary":
        if args.month:
            total = summary_by_month(args.month)
            print(f"Total expenses for month {args.month}: ${total}")
        else:
            total = summary_expense()
            print(f"Total expenses: ${total}")


if __name__ == "__main__":
    main()