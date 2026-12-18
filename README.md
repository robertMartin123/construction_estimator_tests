# Construction Estimator – Test Automation Framework

[![Construction Estimator CI](https://github.com/robertMartin123/construction_estimator_tests/actions/workflows/ci.yml/badge.svg)](https://github.com/robertMartin123/construction_estimator_tests/actions/workflows/ci.yml)

## Overview

This repository contains an independent test automation framework for the Construction Estimator application.

It uses Python, Pytest, Playwright and Requests to validate application behavior through UI and API testing.

The framework is maintained separately from the application under test (SUT).

## Technology Stack

- Python
- Pytest
- Playwright
- pytest-playwright
- Requests
- python-dotenv

## Project Structure

```text
construction_estimator_tests/
│
├── config/
│   └── config.py
│
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   └── test_admin_access.py
│   │
│   └── api/
│       └── test_admin_authorization.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── .env                 # Local configuration (not committed)
```

## Test Coverage

### UI Tests

- Successful administrator login.
- Login attempts with invalid passwords.
- Redirect of unauthenticated users attempting to access the administration page.

### API Tests

- Verify that unauthenticated users cannot create services.
- Verify that unauthenticated users cannot delete services.

## Prerequisites

- Python installed.
- Git installed.
- The Construction Estimator application running and accessible.
- Chromium browser installed through Playwright.

## Installation

Clone the repository:

```bash
git clone https://github.com/robertMartin123/construction_estimator_tests.git
cd construction_estimator_tests
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install the Playwright Chromium browser:

```bash
python -m playwright install chromium
```

## Configuration

Create a `.env` file in the project root:

```text
BASE_URL=http://127.0.0.1:8000
ADMIN_USERNAME=your_admin_username
ADMIN_PASSWORD=your_admin_password
```

Use the administrator credentials configured in the application.

**Security:** Never commit `.env` or expose credentials in source control.

## Running the Tests

Make sure the Construction Estimator application is running before executing the tests.

Run the complete test suite:

```bash
pytest
```

Run UI tests only:

```bash
pytest tests/ui/
```

Run API tests only:

```bash
pytest tests/api/
```

Run with verbose output:

```bash
pytest -v
```



## Application Under Test

The application is maintained in a separate repository:

[Construction Estimator – Application Repository](https://github.com/robertMartin123/robert-web-app)

The test framework communicates with the application through its configured base URL.

## Test Execution

Pytest provides test discovery, execution and reporting in the terminal.

Playwright handles browser automation and synchronization for UI tests, while Requests is used for direct HTTP API testing.

## Continuous Integration

Automated UI and API tests are executed through GitHub Actions on every push to `main` and pull request targeting `main`.
