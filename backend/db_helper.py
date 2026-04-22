import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger = setup_logger("db_helper")

@contextmanager
def get_db_cursor(commt=False):
    """
        Context manager to handle MySQL database connection and cursor lifecycle.
        Ensures that the connection is closed automatically after use.
        """
    # Initialize the database connection
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="root",
        database="expense_manager"
    )

    if mydb.is_connected():
        # dictionary=True returns rows as dicts (e.g., {'amount': 100}) instead of tuples
        # print(f"Connected to {mydb.get_server_info()}")
        cursor = mydb.cursor(dictionary=True)
    else:
        print(f"Failed to connect to {mydb.get_server_info()}")

    # Yield control back to the 'with' block
    yield cursor

    # If the operation was a write (Insert/Update/Delete), commit the changes
    if commt:
        mydb.commit()

    # Cleanup: Close cursor and connection regardless of success or failure
    cursor.close()
    mydb.close()


def fetch_all_records():
    """Retrieves and prints every row from the expenses table."""
    logger.info(f"Fetching all expenses records")
    with get_db_cursor() as cursor:
        cursor.execute(f"SELECT * FROM expenses")
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)
        return expenses


def fetch_expense_for_date(expense_date):
    """
        Retrieves expenses for a specific date.
        Uses parameterized queries (%s) to prevent SQL Injection.
        """
    logger.info(f"Fetching expense for date {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s",(expense_date,))
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)
        return expenses

def insert_expense(expense_date, amount, category, notes):
    """Adds a new expense record and commits the transaction."""
    logger.info(f"Inserting expense {expense_date}")
    with get_db_cursor(commt=True) as cursor:
        cursor.execute("INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",(expense_date, amount, category, notes))


def delete_expense(expense_date):
    """Removes all expenses for a specific date and commits the change."""
    logger.info(f"Deleting expense {expense_date}")
    with get_db_cursor(commt=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))


def fetch_expense_summary(start_date, end_date):
    logger.info(f"Fetching expense summary for {start_date} to {end_date}")
    with get_db_cursor(commt=True) as cursor:
        cursor.execute("""select category, sum(amount) as total from expenses
                                        where expense_date between %s and %s
                                            group by category""",(start_date, end_date))

        data=cursor.fetchall()
        return data


def fetch_month_data():
    logger.info(f"Fetching monthly expense data")
    with get_db_cursor(commt=True) as cursor:
        cursor.execute("SELECT MONTHNAME(expense_date) AS month_name, SUM(amount) AS total_amount FROM expenses GROUP BY MONTHNAME(expense_date);")
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)
        return expenses




if __name__ == "__main__":
    # import os
    # import sys
    # project_dir = os.path.join((os.path.dirname(__file__)), '..')
    # print(project_dir)
    # sys.path.insert(0, project_dir)
    # print(sys.path)
    # fetch_all_records()
    # insert_expense("2024-08-20", 300, "Food", "Masala Papad")
    # fetch_expense_for_date("2024-08-20")
    # delete_expense("2024-08-20")
    # print("Current Records:")
    # fetch_all_records()
    fetch_month_data()
    # summary = fetch_expense_summary("2024-08-01","2024-08-05")
    # for row in summary:
    #     print(row)

