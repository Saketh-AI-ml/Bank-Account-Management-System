# 🏦 Bank Account Management System

## 📌 Project Overview

The **Bank Account Management System** is a beginner-to-intermediate Python Object-Oriented Programming (OOP) project that simulates basic banking operations.

The project allows users to create bank accounts, validate customer information, deposit money, withdraw money, and check account balances.

It is developed using Python classes, objects, instance variables, class variables, methods, and exception handling.

This project is part of my practical Python OOP learning journey.

## 🎯 Project Objectives

- Understand how to design classes and create objects.
- Practice constructors using `__init__()`.
- Understand the difference between class variables and instance variables.
- Implement data validation using `isinstance()`.
- Handle invalid inputs using `ValueError`.
- Implement basic banking operations.
- Practice writing reusable and structured Python code.

## ✨ Features

### 1. Account Creation
- Create a bank account using an account number, account holder name, and initial balance.
- Validate the account holder's name.
- Ensure the account number contains exactly 12 digits.
- Validate the initial account balance.

### 2. Deposit Money
- Deposit money into an existing bank account.
- Validate the deposit amount.
- Update the account balance after a successful deposit.

### 3. Withdraw Money
- Withdraw money from an existing bank account.
- Validate the withdrawal amount.
- Check the available balance before processing a withdrawal.
- Display an insufficient balance message when necessary.

### 4. Balance Enquiry
- Retrieve and display the current account balance.

### 5. Account Details
- Display bank name.
- Display account holder name.
- Display account number.
- Display current account balance.
- Display the total number of accounts.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Code Editor:** Visual Studio Code
- **Version Control:** Git
- **Repository Hosting:** GitHub

## 🧠 Python Concepts Implemented

| Concept | Application |
|---|---|
| Classes | `BankAccount` class |
| Objects | Creating multiple bank accounts |
| Constructor | Initializing account details |
| Class Variables | Bank name and total account count |
| Instance Variables | Account number, holder name, balance |
| Instance Methods | Deposit, withdrawal, balance enquiry |
| `isinstance()` | Validating input data types |
| `strip()` | Checking empty or whitespace-only names |
| `isdigit()` | Validating account numbers |
| Conditional Statements | Input validation and balance checks |
| Exception Handling | Raising `ValueError` |
| Encapsulation basics | Managing account data through methods |

## 📂 Project Structure

```text
Bank-Account-Management-System/
│
├── Bank_account_management.py
├── README.md
└── .gitignore
```

## 🚀 How to Run the Project

### Prerequisites

- Install Python 3.x.
- Install Visual Studio Code.
- Clone or download this repository.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Bank-Account-Management-System
```

### Step 3: Run the Python File

```bash
python Bank_account_management.py
```

## 💻 Sample Usage

```python
account_1 = BankAccount("123456789131", "shiva", 5000)

account_2 = BankAccount("131123456789", "raju", 6000)

account_1.withdraw_amount(4000)

print(account_1.display_balance())

account_1.display_details()
```

### Expected Output

```text
Amount is withdraw from the bank account successfully!

1000

Name of the Bank is: HDFC
Name of the account holder is: shiva
account number of the account holder is: 123456789131
Bank balance of the account holder is: 1000
Number of accounts bank consist: 2
```

## 🔒 Input Validation

The project includes input validation to prevent invalid account information.

| Field | Validation |
|---|---|
| Account Holder Name | Must be a non-empty string |
| Account Number | Must be a 12-digit string |
| Initial Balance | Must be numeric and non-negative |
| Deposit Amount | Must be positive |
| Withdrawal Amount | Must be positive and within available balance |

Invalid inputs raise `ValueError` where applicable.

## 📚 Learning Outcomes

Through this project, I practiced:

- Building a real-world problem using Python OOP.
- Designing a class with multiple responsibilities.
- Writing validation conditions using logical operators.
- Understanding the importance of data types.
- Managing object-specific and class-level information.
- Implementing basic banking operations.
- Debugging errors and improving code quality.

## 🔮 Future Improvements

The following features can be added to make this project more advanced:

- Implement `__slots__` to restrict dynamic instance attributes.
- Add transaction history.
- Implement money transfer between accounts.
- Add account search functionality.
- Add account deletion functionality.
- Implement data persistence using files or databases.
- Add unit testing using Python's `unittest` module.
- Improve input validation and error handling.

## 👨‍💻 Author

**Saketh**

Python Developer in Progress | Learning Python OOP Through Practical Projects

## 📄 License

This project is created for educational and learning purposes.