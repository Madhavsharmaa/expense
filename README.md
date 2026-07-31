# Smart Expense Tracker API

A lightweight RESTful API built with **Flask** to manage personal expenses. The API allows users to add, view, filter, calculate expense totals, and delete expenses. Data is stored locally in a JSON file, so no database setup is required.

---

## Repository

GitHub Repository: https://github.com/Madhavsharmaa/expense

---

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense
- JSON file-based storage
- Input validation
- Unit tests using **pytest**

---

## Project Structure

```text
expense/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
├── data
│   └── expenses.json
├── src
│   └── app.py
└── tests
    ├── __init__.py
    └── test_api.py
```

---

## Prerequisites

- Python 3.10 or later
- pip

---

# Installation

Clone the repository:

```bash
git clone https://github.com/Madhavsharmaa/expense.git
cd expense
```

Create and activate a virtual environment (recommended):

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Server

Start the Flask application:

```bash
python3 src/app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

You should see a response similar to:

```json
{
  "message": "Smart Expense Tracker API is running!"
}
```

---

# Running the Tests

Execute the complete test suite:

```bash
python3 -m pytest
```

Expected output:

```text
============================= test session starts =============================
...
============================== 10 passed ==============================
```

---

# API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome endpoint |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses?category=Food` | Filter expenses by category |
| GET | `/expenses/total` | Calculate overall and category totals |
| DELETE | `/expenses/<expense_id>` | Delete an expense |

---

# Example Request

### POST `/expenses`

```json
{
    "title": "Lunch",
    "amount": 250,
    "category": "Food",
    "date": "2026-07-31"
}
```

Example Success Response:

```json
{
    "message": "Expense added successfully",
    "expense": {
        "id": "generated-uuid",
        "title": "Lunch",
        "amount": 250,
        "category": "Food",
        "date": "2026-07-31"
    }
}
```

---

# Example Response

### GET `/expenses/total`

```json
{
    "overall": 4830,
    "by_category": {
        "Food": 1700,
        "Travel": 430,
        "Entertainment": 500,
        "Bills": 2200
    }
}
```

---

# Technologies Used

- Python 3
- Flask
- JSON
- Pytest
- UUID

---

# Notes

- Expenses are stored in `data/expenses.json`.
- No database is required.
- Each expense is assigned a unique UUID.
- Input validation ensures:
  - Required fields are present.
  - Amount is greater than zero.
  - Date follows the `YYYY-MM-DD` format.
- Appropriate HTTP status codes (`200`, `201`, `400`, and `404`) are returned based on the request outcome.

---

# Author

**Madhav Sharma**

GitHub: https://github.com/Madhavsharmaa