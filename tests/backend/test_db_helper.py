from backend import db_helper
from backend import server
from datetime import date
from fastapi.testclient import TestClient

client = TestClient(server.app)

def test_fetch_expense_for_date():
    data = db_helper.fetch_expense_for_date("2024-08-15")

    assert len(data) == 2
    assert data[0]["expense_date"] == date(2024, 8, 15)
    assert data[0]["amount"] ==  1500
    assert data[0]['category'] == "Food"


def test_create_expense_integration():
    # 1. Prepare the payload (matching your Expense Pydantic model)
    payload = [
        {
            "amount": 45.50,
            "category": "Food",
            "notes": "Dinner at Pizza Hut"
        },
        {
            "amount": 20.0,
            "category": "Transport",
            "notes": "Uber ride"
        }
    ]

    # 2. Define the date for the URL
    target_date = "2024-08-25"

    # 3. Make the POST request
    response = client.post(f"/expenses/{target_date}", json=payload)

    # 4. Assertions
    assert response.status_code == 200
    assert response.json() == {"message": "Expenses inserted successfully"}

    # 5. (Optional but Recommended) Verify the data actually exists in the DB
    from backend import db_helper
    db_data = db_helper.fetch_expense_for_date(target_date)
    assert len(db_data) == 2
    assert db_data[0]["category"] == "Food"

if __name__ == "__main__":
    test_fetch_expense_for_date()
    test_create_expense_integration()