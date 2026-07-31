# AI Usage Notes

## AI Tools Used

- ChatGPT

---

## AI-Generated Components

AI was used to assist with:

- Initial project structure
- Flask API scaffolding
- Route implementation
- Test case generation
- README formatting
- General code review and cleanup

---

## Manual Work Performed

The following aspects were implemented, reviewed, or modified manually:

- Selected Flask instead of FastAPI to keep the solution simple and aligned with the assignment scope.
- Implemented JSON file storage instead of in-memory storage for better persistence.
- Validated all API endpoints using Postman.
- Verified request validation for required fields, amount, category, and date.
- Executed the complete test suite using pytest.
- Reviewed and adjusted response messages and HTTP status codes.
- Simplified the project structure by keeping all API logic inside `src/app.py`.

---

## AI Suggestions Not Used

Some AI suggestions were intentionally not adopted:

- Using FastAPI instead of Flask.
- Splitting the application into multiple modules (`models.py`, `storage.py`, `validators.py`) since the assignment was small enough to keep in a single file.
- Using a database such as SQLite or PostgreSQL.
- Adding authentication and user management.
- Implementing Docker support.

These features were intentionally omitted to keep the implementation focused on the assignment requirements.

---

## Validation Performed

The implementation was verified by:

- Testing every endpoint using Postman.
- Running the full pytest test suite.

```
========================
10 tests passed
========================
```

Additionally, validation confirmed:

- Expense creation
- Listing expenses
- Filtering by category
- Total expense calculation
- Expense deletion
- Invalid input handling
- Appropriate HTTP status codes

---

## Summary

AI was used as a development assistant to accelerate implementation and improve code organization. All generated code was reviewed, modified where necessary, tested locally, and validated before submission.