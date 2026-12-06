import requests


# (1) Function to convert currency
def convert_currency(amount, from_curr, to_curr):

    # API URL using the source currency
    url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"

    try:
        # Send a GET request to the API
        response = requests.get(url, timeout=10)

        # Check whether the request was successful
        response.raise_for_status()

        # Convert API response into a Python dictionary
        data = response.json()

        # Get the exchange rate of the target currency
        rate = data["rates"][to_curr]

        # Get the date of the exchange-rate data
        rate_date = data.get("date", "Date not provided")

        # Calculate the converted amount
        converted_amount = amount * rate

        # Return all three values
        return converted_amount, rate, rate_date

    except requests.exceptions.RequestException:
        print("Network error! Could not connect to the API.")
        return None

    except (KeyError, ValueError):
        print("Invalid or unsupported currency code!")
        return None


# (2) Take input from the user
try:
    amount = float(input("Enter the amount: "))

    if amount <= 0:
        print("Amount must be greater than zero!")

    else:
        from_curr = input("From currency: ").upper()
        to_curr = input("To currency: ").upper()

        # (3) Call the conversion function
        result = convert_currency(amount, from_curr, to_curr)

        # (4) Display the conversion details
        if result is not None:

            converted_amount, rate, rate_date = result

            print("\n========== CURRENCY CONVERTER ==========")
            print(f"Original Amount : {amount:.2f} {from_curr}")
            print(f"Exchange Rate   : 1 {from_curr} = {rate:.2f} {to_curr}")
            print(f"Converted Amount: {converted_amount:.2f} {to_curr}")
            print(f"Rate Date       : {rate_date}")
            print("=========================================")

except ValueError:
    print("Please enter a valid numerical amount!")

