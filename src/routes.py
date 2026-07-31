import uuid

from fastapi import APIRouter, status

from src.schemas import ExpenseCreate
from src.storage import load_expenses, save_expenses

router = APIRouter()


@router.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
)
def create_expense(expense: ExpenseCreate):

    expenses = load_expenses()

    new_expense = {
        "id": str(uuid.uuid4()),
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": str(expense.date),
    }

    expenses.append(new_expense)

    save_expenses(expenses)

    return new_expense


@router.get("/expenses")
def get_expenses():
    expenses = load_expenses()
    return expenses

@router.get("/expenses/category/{category}")
def get_expenses_by_category(category: str):
    expenses = load_expenses()

    filtered_expenses = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return filtered_expenses 

@router.get("/expenses/summary")
def get_summary():
    expenses = load_expenses()

    total_amount = 0

    for expense in expenses:
        total_amount += expense["amount"]

    return {
        "total_expenses": len(expenses),
        "total_amount": total_amount,
    }    

@router.get("/expenses/summary/category")
def get_category_summary():
    expenses = load_expenses()

    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category not in summary:
            summary[category] = 0

        summary[category] += expense["amount"]

    return summary    

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: str):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            return {
                "message": "Expense deleted successfully."
            }

    return {
        "message": "Expense not found."
    }    