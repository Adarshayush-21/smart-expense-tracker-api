from datetime import date

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Expense title",
    )

    amount: float = Field(
        ...,
        gt=0,
        description="Expense amount",
    )

    category: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Expense category",
    )

    date: date


class Expense(ExpenseCreate):
    id: str