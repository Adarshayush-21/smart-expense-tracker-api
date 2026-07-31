# AI Usage Notes

## AI Tool Used

ChatGPT (OpenAI)

---

## How AI Was Used

I used ChatGPT as a learning and guidance tool throughout the development of this project. It helped me understand FastAPI concepts, API design, request validation, project structure, and writing unit tests with pytest. I also used it to clarify Python concepts whenever I encountered issues during development.

---

## AI-Generated vs. My Work

AI was mainly used to provide explanations, examples, and guidance while building the project.

I was responsible for:

- Setting up the project structure
- Implementing the API endpoints
- Integrating the different modules
- Running and debugging the application
- Testing the API using Swagger UI
- Writing and running the unit tests
- Fixing errors encountered during development
- Verifying that all assignment requirements were satisfied

---

## What I Validated or Changed

I did not use AI-generated code without verification.

After each implementation, I:

- Tested every endpoint using Swagger UI
- Ran the complete test suite using pytest
- Fixed issues such as JSON decoding errors caused by an empty `expenses.json` file
- Verified that data was correctly stored and retrieved from the JSON file
- Confirmed that the API matched the assignment requirements before committing the code

---

## AI Suggestions I Did Not Use

Some suggestions were intentionally not included.

For example:

- Returning HTTP 404 when deleting a non-existent expense instead of returning a success response with a message.
- Adding additional production-level features and complexity that were outside the scope of the assignment.

I decided to keep the implementation focused on the assignment requirements and avoid introducing unnecessary changes before submission.

---

## Design Decisions

- FastAPI was selected because it provides automatic validation, excellent performance, and built-in API documentation.
- A JSON file was used for storage because the assignment did not require a database.
- UUIDs were used to generate unique identifiers for expenses.
- Pydantic models were used for request validation.
- Pytest was used to verify the application's functionality through automated tests.

---

## Final Verification

Before submission, I manually tested all API endpoints using Swagger UI and confirmed that all automated tests passed successfully using pytest.