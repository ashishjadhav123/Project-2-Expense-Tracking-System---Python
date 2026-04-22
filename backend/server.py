from fastapi import FastAPI, HTTPException
from datetime import date
import db_helper
# from backend import db_helper
from typing import List
from pydantic import BaseModel


app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date


@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expense(expense_date: date):
    expense = db_helper.fetch_expense_for_date(expense_date=expense_date)
    return expense


@app.post("/expenses/{expense_date}")
def create_expense(expense_date: date, expenses: List[Expense]):

    db_helper.delete_expense(expense_date=expense_date)

    for expense in expenses:
        db_helper.insert_expense(expense_date=expense_date, amount=expense.amount, category=expense.category, notes=expense.notes)

    return {"message":"Expenses inserted successfully"}


@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(start_date=date_range.start_date, end_date=date_range.end_date)

    if data is None:
        raise HTTPException(status_code=404, detail="No data found")

    total = sum([row['total'] for row in data])
    breakdown = {}

    for row in data:
        percentage = row['total'] / total * 100 if total > 0 else 0

        breakdown[row['category']] = {
            "total": row['total'],
            "percentage": round(percentage, 2),
        }

    return breakdown


@app.get("/month_expenses/")
def get_month_expense():
    expense = db_helper.fetch_month_data()
    return expense