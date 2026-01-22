# API Automation – Pytest & Python

This project is an automated API testing suite built with **Python**, **Pytest**, and **Requests**. It targets the [Restful Booker API](https://restful-booker.herokuapp.com).

## Features

- **Decoupled API Client**: A reusable `APIClient` class handling requests and logging.
- **Session-based Authentication**: Automatically retrieves and uses an auth token for protected endpoints.
- **Parametrized Tests**: Data-driven testing for booking creation.
- **Negative Testing**: Validation of error codes for edge cases.
- **Rich Reporting**: Generates HTML and JUnit XML reports.

## Project Structure

```text
├── client/
│   └── api_client.py     # Core API wrapper
├── tests/
│   ├── conftest.py       # Fixtures (api_client, auth_token, etc.)
│   ├── test_booking.py   # Happy path flow (CRUD)
│   └── test_negative.py  # Negative scenarios
├── pytest.ini            # Pytest configuration
├── requirements.txt      # Project dependencies
└── README.md             # Documentation
```

## Setup

1. **Clone the repository** (if applicable).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running Tests

### Run all tests

```bash
pytest
```

### Run with HTML Report

The project is configured to generate an HTML report by default via `pytest.ini`. You can find it as `report.html` after the run.

To run manually with a specific report name:

```bash
pytest --html=my_report.html --self-contained-html
```

### Run with JUnit XML Report

```bash
pytest --junitxml=results.xml
```

### Run Specific Test File

```bash
pytest tests/test_booking_flow.py
```

## Assertion Strategy

- **Status Codes**: Every response is first checked for the correct HTTP status code.
- **Field Validation**: Specific fields (e.g., `firstname`, `totalprice`) are validated rather than comparing the entire response body, ensuring tests are robust to minor schema additions.
- **State Verification**: After deletion, a GET request confirms the resource is truly gone (returning 404).

## API Client Implementation

The `APIClient` handles base URL construction, proper timeouts (10s), and logs all requests and responses to the console for easier debugging.
