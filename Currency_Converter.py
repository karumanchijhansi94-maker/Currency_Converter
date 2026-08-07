# Currency Converter


print("===== Currency Converter =====")

# Fixed exchange rates
rates = {
    "USD": 1.0,
    "INR": 95.06,
    "EUR": 0.86,
    "GBP": 0.74,
    "JPY": 147.00
}

print("\nAvailable currencies:")
print("USD - US Dollar")
print("INR - Indian Rupee")
print("EUR - Euro")
print("GBP - British Pound")
print("JPY - Japanese Yen")

try:
    amount = float(input("\nEnter amount: "))
    from_currency = input("Enter source currency: ").upper()
    to_currency = input("Enter target currency: ").upper()

    if amount < 0:
        print("Amount cannot be negative.")

    elif from_currency not in rates or to_currency not in rates:
        print("Invalid currency code.")

    else:
        # Convert source currency to USD
        amount_in_usd = amount / rates[from_currency]

        # Convert USD to target currency
        converted_amount = amount_in_usd * rates[to_currency]

        print("\n===== Conversion Result =====")
        print(f"{amount:.2f} {from_currency} = "
              f"{converted_amount:.2f} {to_currency}")

except ValueError:
    print("Please enter a valid amount.")