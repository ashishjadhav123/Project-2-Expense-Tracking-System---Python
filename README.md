# 📊 Expense Management System

A full-stack application built with FastAPI, Streamlit, and MySQL to track, manage, and analyze daily expenses.

## 📂 Project Structure
- **backend/** : Contains the FastAPI application logic and API endpoints.

- **database/**: SQL scripts for schema creation and the db_helper.py for database connectivity.

- **frontend/**: Streamlit dashboard code for the user interface.

- **log/**: Directory for storing application logs (errors and transactions).

- **requirements.txt**: List of Python dependencies required to run the project.

## 🛠️ Tech Stack
- Frontend: Streamlit (Python)

- Backend: FastAPI (Python)

- Database: MySQL

- Libraries: Pandas, Requests, MySQL-Connector, Pydantic

## 🚀 Setup Instructions
Follow these steps to get the project running on your local machine.


1. Clone the Repository Bash
```bash
    git clone <your-repo-link>
    cd expense-management-system
```

2. Set Up a Virtual Environment
```bash
python -m venv .venv
# Activate on Windows:
.venv\Scripts\activate
# Activate on Mac/Linux:
source .venv/bin/activate
```

3. Install Dependencies
```bash
pip install -r requirements.txt
```

4. Database Configuration
```bash
Open your MySQL terminal or Workbench.
```

### Create a database named expense_db.

Run the SQL script located in database/ to create the expenses table.

Update the database credentials (host, user, password) in database/db_helper.py.

5. Running the Application

You need to run the backend and the frontend in two separate terminals.

Terminal 1: Start the Backend (API)
```bash
cd backend
uvicorn main:app --reload
The API will be live at http://localhost:8000.
```

Terminal 2: Start the Frontend (UI)
```bash
streamlit run frontend/app.py
The dashboard will open in your browser at http://localhost:8501.
```

## 💡 Key Features
- Add/Update Expenses: Log daily spending across categories like Food, Rent, and Shopping.

- Analytics Dashboard: View expense summaries by date range with percentage breakdowns.

- Data Persistence: All records are stored securely in a MySQL database.

- Logging: System activity and errors are tracked in the /log folder for debugging.

## 📝 Usage Tips
- Ensure the Backend is running before starting the Frontend, otherwise, the UI will show "Connection Error."

- When adding expenses, use the YYYY-MM-DD format or the built-in date picker.

