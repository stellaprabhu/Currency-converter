print("=== CURRENCY CONVERTER ===")

# Exchange rates (example rates — you can update them)
rates = {
    'USD': 84.0,     # 1 USD = 84 INR
    'EUR': 90.5,     # 1 EUR = 90.5 INR
    'JPY': 0.56,     # 1 JPY = 0.56 INR
    'GBP': 104.7,    # 1 GBP = 104.7 INR
    'INR': 1.0       # 1 INR = 1 INR
}

# Display available currencies
print("\nAvailable currencies:")
for currency in rates:
    print(currency, end="  ")

# Take inputs from user
from_currency = input("\n\nConvert from (currency code): ").upper()
to_currency = input("Convert to (currency code): ").upper()
amount = float(input("Enter the amount: "))

# Check if currency codes are valid
if from_currency in rates and to_currency in rates:
    # Convert amount to INR first, then to target currency
    in_inr = amount * rates[from_currency]
    converted = in_inr / rates[to_currency]

    print(f"\n{amount:.2f} {from_currency} = {converted:.2f} {to_currency}")
else:
    print("\nInvalid currency code entered.")
