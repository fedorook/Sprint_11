# Bulletin Board API Testing Project

This project contains automated API tests for the "Board" (Доска) educational service, focusing on user management and advertisement operations.

## Project Overview

The testing framework validates core functionality of a bulletin board application including:
- User registration and authentication
- Advertisement creation, editing, and deletion
- Authorization and permission validation

## Project Structure

```
Sprint_11/
├── tests/                      # Test modules
│   ├── test_create_user.py     # User registration tests
│   ├── test_login_user.py      # User authentication tests
│   ├── test_create_ad.py       # Advertisement creation tests
│   ├── test_edit_ad.py         # Advertisement editing tests
│   └── test_delete_ad.py       # Advertisement deletion tests
├── services/                   # Business logic layer
│   ├── api_client.py           # HTTP client wrapper
│   ├── user_service.py         # User-related operations
│   └── ad_service.py           # Advertisement operations
├── helpers/                    # Utility functions
│   └── generators.py           # Data generation utilities
├── data.py                     # Configuration and test data
├── conftest.py                 # Pytest fixtures
└── requirements.txt            # Project dependencies
```

## Test Coverage

### User Management
- **Registration**: Successful user creation with unique email
- **Duplicate Registration**: Validation of email uniqueness constraint
- **Authentication**: Login functionality for registered users

### Advertisement Management
- **Creation**: Advertisement creation by authenticated users
- **Editing**: Advertisement modification by owner
- **Unauthorized Editing**: Permission validation for cross-user operations
- **Deletion**: Advertisement removal functionality

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure Chrome browser is installed for traffic analysis (if needed)

## Running Tests

Execute all tests:
```bash
pytest
```

Run specific test module:
```bash
pytest tests/test_create_user.py
```

Run tests with Allure reporting:
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Configuration

The API endpoint configuration is stored in `data.py`:
- Base URL: `https://qa-desk.stand.praktikum-services.ru/api/`
- Endpoints for registration, login, and advertisement operations

## Key Features

- **Independent Tests**: Each test is completely isolated
- **Dynamic Data Generation**: Using Faker library for realistic test data
- **Fixture-Based Setup**: Pytest fixtures for user creation and authentication
- **Allure Integration**: Enhanced reporting with step-by-step documentation
- **Modular Architecture**: Separation of concerns with service layer pattern

## Dependencies

- `pytest` - Testing framework
- `requests` - HTTP library
- `allure-pytest` - Reporting enhancement
- `faker` - Test data generation

## API Testing Approach

This project demonstrates reverse-engineering API endpoints by:
1. Analyzing network traffic using browser DevTools
2. Extracting request/response patterns
3. Implementing programmatic API interactions
4. Validating business logic through automated tests

The tests cover both positive scenarios (successful operations) and negative scenarios (validation of security constraints and error handling).