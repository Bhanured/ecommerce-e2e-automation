# E-Commerce End-to-End Test Automation Framework

A UI test automation framework built with **Python, Playwright, and Pytest** to test essential e-commerce workflows on the Demo Web Shop application.

## Project Overview

This project automates key user journeys on an e-commerce website. It uses the Page Object Model (POM) to keep page interactions separate from test logic and reusable Pytest fixtures to reduce duplication.

## Tech Stack

- **Language:** Python
- **Browser automation:** Playwright
- **Test framework:** Pytest
- **Design pattern:** Page Object Model (POM)
- **Test data:** Python configuration modules

## Test Coverage

The framework covers the following areas:

- User login and validation scenarios
- User registration
- Product search and selection
- Shopping cart operations
- Product configuration and options
- Checkout workflows

## Project Structure

```text
ecommerce-e2e-automation/
├── pages/          # Page Object Model classes
├── tests/          # Automated test cases
├── test_data/      # Reusable test data
├── reports/        # Test reports
├── conftest.py     # Shared Pytest fixtures
├── pytest.ini      # Pytest configuration
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ecommerce-e2e-automation
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m playwright install
```

### 4. Run the tests

Run the complete test suite:

```bash
python -m pytest
```

Run tests with detailed output:

```bash
python -m pytest -v
```

## Framework Design

- **Page Object Model:** Organizes page locators and interactions into reusable classes.
- **Reusable fixtures:** Shares common setup, including authenticated browser sessions where required.
- **Reusable test data:** Keeps product configuration values separate from test logic.
- **Maintainable tests:** Separates test scenarios from page interactions to make future updates easier.

## Application Under Test

Demo Web Shop: https://demowebshop.tricentis.com/

This is a practice automation project using a publicly accessible demo application. It is not affiliated with or endorsed by the application provider.

## Future Improvements

- Expand data-driven testing
- Improve HTML test reporting
- Integrate automated execution with GitHub Actions
- Expand browser coverage

