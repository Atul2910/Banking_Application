# 🏦 Banking Application (Python - Menu Driven Program)

## 📌 Project Description

This is a simple command-line Banking Application built using Python.\
The program allows users to:

-   Check Account Balance
-   Deposit Money
-   Withdraw Money
-   Update KYC Documents
-   Check KYC Status
-   Quit the Application

The program runs using a **menu-driven system** inside an infinite loop
and stops only when the user selects the Quit option.

------------------------------------------------------------------------

## 🛠 Technologies Used

-   Python 3
-   Functions
-   Global Variables
-   Dictionaries
-   While Loop
-   Conditional Statements

------------------------------------------------------------------------

## 📂 File Reference

Main Python file:\
fileciteturn0file0

------------------------------------------------------------------------

## 🔎 Step-by-Step Explanation

### 1️⃣ Initialize Global Variables

``` python
balance = 0.0
kyc_documents = {}
```

-   `balance` stores the account balance.
-   `kyc_documents` stores user KYC details in dictionary format.

------------------------------------------------------------------------

### 2️⃣ Function: Check Balance

``` python
def check_balance():
    print(f'your balance is {balance}')
```

-   Displays the current balance.

------------------------------------------------------------------------

### 3️⃣ Function: Deposit Amount

``` python
def deposit_amount(amt):
```

-   Checks if amount is greater than 0.
-   If valid → Adds amount to balance.
-   If invalid → Shows error message.

------------------------------------------------------------------------

### 4️⃣ Function: Withdraw Amount

``` python
def withdraw_amount(amt):
```

-   Checks if withdrawal amount is valid.
-   Deducts amount from balance.
-   Shows error if invalid input.

------------------------------------------------------------------------

### 5️⃣ Function: Update KYC

``` python
def update_kyc(docs):
```

-   Accepts dictionary of documents.
-   Updates the global `kyc_documents` dictionary.

------------------------------------------------------------------------

### 6️⃣ Function: Check KYC

``` python
def check_kyc():
```

-   If no documents → Displays "KYC not done".
-   Otherwise → Prints all stored KYC documents.

------------------------------------------------------------------------

### 7️⃣ Infinite Menu Loop

``` python
while True:
```

-   Displays menu options.
-   Takes user input.
-   Calls respective function.
-   Breaks loop when user selects Quit.

------------------------------------------------------------------------

## ▶️ How to Run the Program

1.  Install Python (if not installed)
2.  Save the Python file
3.  Open terminal / command prompt
4.  Run the file using:

``` bash
python filename.py
```

------------------------------------------------------------------------

## 📈 Learning Outcomes

By building this project, you practice:

-   Function creation
-   Global variable handling
-   Dictionary operations
-   User input handling
-   Loop control with break
-   Menu-driven program logic

------------------------------------------------------------------------

## 🚀 Future Improvements

-   Prevent negative balance withdrawals
-   Store transaction history
-   Convert program to OOP (Class-based system)
-   Save data to CSV file
-   Add proper exception handling

------------------------------------------------------------------------

## 👨‍💻 Author

Atul Kumar

------------------------------------------------------------------------

### ⭐ Thank You for Banking With Us!
