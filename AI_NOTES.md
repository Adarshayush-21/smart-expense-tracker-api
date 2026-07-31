# AI Usage Notes

## AI Tool Used

ChatGPT (OpenAI)

---

## How AI Was Used

I used ChatGPT as a learning and guidance tool while building this project.

The AI helped me understand FastAPI concepts, API design, project structure, and testing with pytest. It also provided explanations for Python syntax and suggested improvements during development.

---

## What I Implemented

I manually created the project, organized the files, implemented the API endpoints, tested the application, and verified the output using Swagger UI and pytest.

I also made changes based on testing results and fixed issues that occurred during development.

---

## Problems Faced

Some challenges I encountered while building the project were:

- Handling an empty `expenses.json` file, which caused a JSON decoding error.
- Understanding how FastAPI routing works.
- Writing unit tests using `pytest`.
- Managing JSON file read and write operations correctly.

These issues were resolved through debugging and testing.

---

## Design Decisions

- Used FastAPI because it is lightweight and easy to build REST APIs.
- Chose JSON file storage instead of a database to match the project requirements.
- Used UUIDs to generate unique IDs for each expense.
- Used Pydantic models for request validation.
- Added unit tests to verify that all endpoints work correctly.

---

## Verification

After implementing each feature, I tested the endpoints using Swagger UI.

Finally, I wrote automated tests using `pytest`, and all tests passed successfully.
