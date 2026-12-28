# API Testing with Python, Requests & Pytest

Automated CRUD (Create, Read, Update, Delete) API testing script using Python's `requests` library and `pytest`, targeting the [JSONPlaceholder](https://jsonplaceholder.typicode.com/) mock REST API.

## Features

- **Class-Based API Wrapper (`api`):** Encapsulates `GET`, `POST`, `PUT`, and `DELETE` HTTP operations into reusable methods.
- **Parameterized Testing:** Uses `@pytest.mark.parametrize` to run the same CRUD test suite against multiple API endpoints automatically.
- **Console Logging:** Prints HTTP status codes and JSON responses for each request during execution.

## Project Structure

```text
API_Testing/
├── pytest/
│   └── api_test.py    # Main API test script with the `api` class and pytest tests
└── README.md          # Project documentation
