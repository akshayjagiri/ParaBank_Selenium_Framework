# ParaBank Selenium Automation Framework

## Project Overview

This project is an end-to-end web application automation testing framework developed using **Python, Selenium WebDriver, and Pytest**.

The framework automates important banking functionalities of the ParaBank demo application. It follows the **Page Object Model (POM)** design pattern to maintain reusable, readable, and maintainable automation code.

The project focuses on UI automation testing and functional validation of banking operations.

## Application Under Test

- **Application:** ParaBank
- **URL:** https://parabank.parasoft.com/parabank/index.htm
- **Testing Type:** Functional Testing and UI Automation Testing
- **Automation Tool:** Selenium WebDriver

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution framework |
| Pytest HTML | HTML test reporting |
| Pytest-xdist | Parallel test execution support |
| Page Object Model | Framework design pattern |
| PyCharm | IDE |
| Git & GitHub | Version control |

## Project Structure

```text
ParaBank_Selenium_Framework/
│
├── Pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── home_page.py
│   ├── accounts_page.py
│   ├── transfer_page.py
│   ├── billpay_page.py
│   ├── transactions_page.py
│   └── contact_page.py
│
├── Tests/
│   ├── __init__.py
│   ├── test_login.py
│   ├── test_accounts.py
│   ├── test_transfer.py
│   ├── test_billpay.py
│   ├── test_transactions.py
│   ├── test_contact.py
│   └── test_logout.py
│
├── Utilities/
│   └── screenshot.py
│
├── reports/
│   └── final_report.html
│
├── screenshots/
│
├── logs/
│
├── config/
│   └── config.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Automated Test Scenarios

The framework currently contains 10 automated test cases.

### 1. Login Module
- Verify login page functionality.
- Verify valid user login.
- Verify invalid login credentials.

### 2. Accounts Module
- Verify Accounts Overview.
- Verify total account count.
- Open a new savings account.
- Verify the newly generated account number.

### 3. Transfer Funds Module
- Navigate to Transfer Funds.
- Select source and destination accounts.
- Enter transfer amount.
- Verify successful fund transfer.

### 4. Bill Payment Module
- Navigate to Bill Pay.
- Enter payee details.
- Enter payment information.
- Verify successful bill payment.

### 5. Find Transactions Module
- Navigate to Find Transactions.
- Verify that the transaction search page is displayed.

### 6. Update Contact Information
- Navigate to Update Contact Info.
- Update customer details.
- Verify successful profile update.

### 7. Logout Module
- Click the Logout option.
- Verify that the login page is displayed.

## Framework Features

- Page Object Model (POM) implementation.
- Reusable BasePage methods.
- Centralized locators.
- Explicit waits for synchronization.
- Pytest fixtures for WebDriver setup.
- Reusable test setup and teardown.
- Logging mechanism.
- Screenshot capture for test failures.
- Pytest markers for regression testing.
- HTML test execution reports.

## Installation and Setup

### Prerequisites

- Python 3.x
- Google Chrome browser
- PyCharm IDE
- Git

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd ParaBank_Selenium_Framework
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Test Execution

### Run All Test Cases

```bash
python -m pytest Tests -v -s
```

### Run a Specific Test File

```bash
python -m pytest Tests/test_login.py -v -s
```

### Run Regression Tests

```bash
python -m pytest Tests -m regression -v -s
```

### Generate HTML Report

```bash
python -m pytest Tests -v -s --html=reports/final_report.html --self-contained-html
```

After execution, open `reports/final_report.html` in a browser to view the test results.

## Test Execution Results

The complete regression execution was successfully completed.

| Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Skipped | 0 |
| Execution Time | 1 minute 26 seconds |

**Execution Status: All 10 test cases passed successfully.**

## Design Pattern

This framework follows the Page Object Model design pattern.

- **Pages:** Contains page classes, locators, and reusable page actions.
- **Tests:** Contains test scenarios and assertions.
- **BasePage:** Contains common Selenium methods.
- **conftest.py:** Manages WebDriver fixtures and test setup.
- **config:** Stores application configuration and test data.
- **Utilities:** Contains reusable helper functions.
- **Reports:** Stores HTML execution reports.

## Future Enhancements

- Add more positive and negative test scenarios.
- Implement detailed transaction search validations.
- Add data-driven testing using external test data.
- Integrate with Jenkins for CI/CD.
- Add cross-browser testing.
- Integrate Allure reporting.
- Upload automated test execution results to a CI pipeline.

## Author

**Akshay Jagiri**

QA Automation Testing Project

**Skills:** Python | Selenium WebDriver | Pytest | Manual Testing | Automation Testing | Page Object Model

---

**Note:** This project is developed for learning and demonstrating web UI automation testing skills using a demo banking application.
