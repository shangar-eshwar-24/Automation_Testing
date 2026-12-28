# Automation Testing

A Python-based automation testing repository covering **Web UI Automation, API Testing, Selenium WebDriver, Pytest, Page Object Model (POM), Excel Data-Driven Testing, and Allure Reporting**.

## Overview

This repository contains practical automation testing exercises developed using Python. It includes Selenium-based web application testing, REST API testing, and automated test execution with Pytest.

## Technologies Used

- **Python** – Programming language
- **Selenium WebDriver** – Browser automation
- **Pytest** – Test execution and parameterization
- **Allure** – Test reporting
- **OpenPyXL** – Excel test data handling
- **Requests** – HTTP API testing
- **Flask** – Backend API development

## Repository Structure

```text
Automation_Testing/
│
├── API_Testing/
│   ├── Bank_API_Testing/
│   │   ├── bank_app.py
│   │   ├── test_bank_get.py
│   │   ├── test_bank_post.py
│   │   ├── test_bank_put.py
│   │   └── test_bank_delete.py
│   │
│   └── pytest/
│       └── api_test.py
│
├── Selenium_pytest/
│   ├── Basics/
│   │   ├── py_connect_xl.py
│   │   └── test.xlsx
│   │
│   ├── test.xlsx
│   └── test_saucedemo.py
│
├── Complete_Sauce_Test_With_Allure_Test_Report/
│   ├── test.xlsx
│   ├── test_sauce.py
│   └── allure-results/
│
└── README.md
```

## 1. Selenium Automation Testing

**Folder:** `Selenium_pytest/`

Web application automation using Selenium WebDriver and Pytest.

Features:
- Browser automation using Selenium.
- Page Object Model (POM) implementation.
- Login validation using multiple test credentials.
- Excel-based data-driven testing.
- Product selection and cart management.
- Checkout and customer information validation.
- Parameterized test execution using Pytest.

**Application:** [SauceDemo](https://www.saucedemo.com/)

## 2. API Testing

**Folder:** `API_Testing/`

REST API testing using Python Requests and Flask.

### Bank API Testing

A demo banking application developed using Flask.

API operations covered:

| HTTP Method | Functionality |
|---|---|
| GET | Retrieve account balance and beneficiary details |
| POST | Login, add beneficiaries and transfer money |
| PUT | PUT method practice |
| DELETE | Delete beneficiaries |

Additional concepts:
- HTTP status code validation.
- JSON request and response handling.
- Bearer token authentication.
- API response validation.
- Positive and negative test scenarios.

### Pytest API Practice

Practice API requests using the JSONPlaceholder testing API.

Concepts include:
- GET requests
- POST requests
- PUT requests
- DELETE requests
- Pytest parameterization

## 3. Allure Test Reporting

**Folder:** `Complete_Sauce_Test_With_Allure_Test_Report/`

End-to-end SauceDemo automation with Allure reporting integration.

Features:
- Allure feature and story annotations.
- Descriptive test titles.
- Excel-driven test data.
- Separate login and checkout test cases.
- Automated browser execution.
- Test execution results using Allure.

### Generate Allure Results

```bash
pytest -v -s --alluredir=allure-results
```

### Generate Allure HTML Report

```bash
allure serve allure-results
```

*Allure Commandline must be installed separately to generate and serve HTML reports.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shangar-eshwar-24/Automation_Testing.git
```

### 2. Navigate to the Project

```bash
cd Automation_Testing
```

### 3. Install Dependencies

```bash
pip install selenium pytest openpyxl requests flask allure-pytest
```

### 4. Run Selenium Tests

Navigate to the relevant Selenium project folder:

```bash
cd Selenium_pytest
pytest -v -s
```

### 5. Run Bank API Tests

Open a terminal:

```bash
cd API_Testing/Bank_API_Testing
python bank_app.py
```

Start another terminal and execute the required API test script:

```bash
python test_bank_post.py
```

Replace the filename with the relevant GET, PUT or DELETE test script when required.

## Learning Objectives

- Understanding software test automation.
- Implementing Selenium WebDriver.
- Applying Page Object Model architecture.
- Performing data-driven testing with Excel.
- Writing and executing Pytest test cases.
- Testing REST APIs using Python Requests.
- Developing mock REST APIs using Flask.
- Validating HTTP responses and JSON data.
- Generating automation test reports using Allure.

## Author

**Shangaranarayanan M**

GitHub: [shangar-eshwar-24](https://github.com/shangar-eshwar-24)

---

If you find this repository useful, feel free to explore the projects and practice the automation testing concepts.
