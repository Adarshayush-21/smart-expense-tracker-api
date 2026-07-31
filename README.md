# Smart Expense Tracker API

## About the Project

This project is a simple REST API built using FastAPI for managing personal expenses. It allows users to add expenses, view all saved expenses, filter them by category, generate summaries, and delete expenses.

The application stores data in a JSON file instead of a database to keep the project simple and focused on API development.

---

## Features

- Create a new expense
- Retrieve all expenses
- Filter expenses by category
- View expense summaries
- Delete an expense
- JSON-based data storage
- Interactive Swagger API documentation
- Unit testing with pytest

---

## Technologies Used

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Pytest

---

## Project Structure

```text
smart-expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── expenses.json
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── routes.py
│   ├── schemas.py
│   ├── storage.py
│   ├── utils.py
│   └── constants.py
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_create_expense.py
    ├── test_get_expenses.py
    ├── test_filter_expenses.py
    ├── test_summary.py
    └── test_delete_expense.py
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Adarshayush-21/smart-expense-tracker-api.git
```

Navigate to the project folder:

```bash
cd smart-expense-tracker-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

Start the FastAPI server:

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```
## API Documentation

After starting the server, open the following URL in your browser to access the interactive Swagger documentation:

http://127.0.0.1:8000/docs
---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/expenses` | Create a new expense |
| GET | `/expenses` | Get all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/summary` | Get overall expense summary |
| GET | `/expenses/summary/category` | Get category-wise summary |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

---

## Run Tests

Run all tests:

```bash
pytest
```

Example output:

```text
======================
5 passed
======================
```

---

## Example Expense

```json
{
    "title": "Lunch",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
}
```

---

## Notes

- This project uses a JSON file for storage instead of a database.
- Input validation is handled using Pydantic models.
- Automated tests are written using pytest.
- Swagger UI is available for testing all endpoints.

---

---

## Future Improvements

- Database integration (SQLite/PostgreSQL)
- User authentication
- Update expense endpoint
- Pagination
- Docker support

---

## Author

Adarsh K S

