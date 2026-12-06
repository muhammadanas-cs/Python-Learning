# 💱 Real-Time Currency Converter – Python Project

## 💡 Project Overview

This is a command-line Python application that converts monetary amounts between global currencies in real time. Using the `requests` library and the ExchangeRate-API, it fetches live exchange rates, performs accurate conversions, and displays the exchange rate, converted value, and rate update date in a clean terminal layout.

## 🎯 Aim

The aim of this project is to build a practical, API-driven currency converter in Python while learning how to make HTTP `GET` requests, parse JSON responses, handle network and input exceptions, and return multiple values from a function.

## ⚙️ Key Features

* **🌐 Live Exchange Rates:** Fetches real-time conversion rates from `api.exchangerate-api.com` for any supported currency code (e.g., `USD`, `PKR`, `EUR`, `GBP`, `AED`).
* **✅ Input Validation:** Ensures entered amounts are positive numbers and automatically converts currency codes to uppercase (`.upper()`).
* **🛡️ Robust Error Handling:** Gracefully handles network failures, timeouts, HTTP errors (`raise_for_status()`), invalid currency codes (`KeyError`), and non-numeric inputs (`ValueError`).
* **📊 Detailed Conversion Summary:** Displays the original amount, current exchange rate, converted total (formatted to 2 decimal places), and the date of the exchange rate.

## 🛠️ Technologies & Libraries Used

* **Language:** Python 3
* **External Library:** `requests` (for HTTP API calls)
* **API:** ExchangeRate-API (`v4`)
* **IDE / Environment:** VS Code / Any Python IDE or Terminal

## 🧠 Core Programming Concepts

| Concept | Implementation in Project |
| :--- | :--- |
| **REST API Integration (`requests`)** | Uses `requests.get(url, timeout=10)` and `response.raise_for_status()` to fetch live currency data safely. |
| **JSON Parsing (`.json()`)** | Converts the raw HTTP response into a Python dictionary and accesses nested keys (`data["rates"][to_curr]`) and safe defaults (`data.get()`). |
| **Tuple Unpacking** | `convert_currency()` returns three values (`converted_amount, rate, rate_date`) unpacked cleanly by the caller. |
| **Exception Handling (`try-except`)** | Separately catches `requests.exceptions.RequestException` for network issues and `(KeyError, ValueError)` for invalid inputs or currency codes. |
| **String & Number Formatting** | Uses `.upper()` to standardize currency codes and `f-strings` (`:.2f`) to format monetary values cleanly. |

## 📚 What I Learned

* How to interact with external REST APIs in Python using the `requests` library.
* How to safely extract data from nested JSON objects using dictionary indexing and `.get()`.
* How to handle network timeouts and API errors cleanly without crashing the program.
* How to return and unpack multiple values from a Python function.

## 🚀 Getting Started

### Prerequisites

* Make sure **Python 3** is installed on your machine.
* Install the `requests` library if you haven't already:
  ```bash
  pip install requests
  ```

### Installation & Execution

1. Clone the repository or download `currency_converter.py`.
2. Open your terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python Currency_Converter.py
   ```

