# 💱 Currency Converter using Python

A simple **Currency Converter** built using Python. This beginner-friendly project converts an amount from one currency to another using predefined exchange rates.

## 📌 Features

* Converts between multiple currencies
* Supports USD, INR, EUR, GBP, and JPY
* Accepts decimal amounts
* Validates currency codes
* Handles invalid input
* Uses a simple dictionary to store exchange rates
* No external libraries required

## 💱 Supported Currencies

| Code | Currency      |
| ---- | ------------- |
| USD  | US Dollar     |
| INR  | Indian Rupee  |
| EUR  | Euro          |
| GBP  | British Pound |
| JPY  | Japanese Yen  |

> **Note:** The exchange rates in this beginner project are predefined and may not reflect current market rates.

## ⚙️ How It Works

The program stores exchange rates in a Python dictionary:

```python
rates = {
    "USD": 1.0,
    "INR": 95.06,
    "EUR": 0.86,
    "GBP": 0.74,
    "JPY": 147.00
}
```

The program first converts the source currency to USD and then converts the USD value to the selected target currency.

## 💻 Technologies Used

* Python 3
* Python Dictionary
* No external libraries

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/currency-converter-python.git
```

### 2. Navigate to the project folder

```bash
cd currency-converter-python
```

### 3. Run the program

```bash
python currency_converter.py
```

## 🖥️ Example Output

```text
===== Currency Converter =====

Available currencies:
USD - US Dollar
INR - Indian Rupee
EUR - Euro
GBP - British Pound
JPY - Japanese Yen

Enter amount: 100
Enter source currency: USD
Enter target currency: INR

===== Conversion Result =====
100.00 USD = 9506.00 INR
```

## ❌ Invalid Currency Example

```text
Enter amount: 100
Enter source currency: ABC
Enter target currency: INR

Invalid currency code.
```

## 📂 Project Structure

```text
currency-converter-python/
│
├── currency_converter.py
└── README.md
```

## 📚 Python Concepts Practiced

This project helps practice:

* Variables
* User input
* `float()`
* Dictionaries
* Dictionary lookup
* `if / elif / else`
* `try / except`
* `ValueError`
* String methods
* `.upper()`
* Arithmetic operations
* f-strings

## 🎯 Future Improvements

Possible improvements for future versions:

* Add more currencies
* Use live exchange rates through an API
* Add a graphical user interface (GUI)
* Add conversion history
* Allow users to select currencies from a menu
* Add date-based exchange rates

## 👩‍💻 Author

**Karumanchi Jhansi**

This project was created as part of my journey to learn Python and build projects for GitHub.

---

