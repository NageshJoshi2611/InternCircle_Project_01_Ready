"""InternCircle Project 01: Interactive Calculator & Unit Converter
Author: Nagesh Subhash Joshi
Currency rates are illustrative demo values, not live exchange rates.
"""
CONVERSION_FACTORS = {"km_to_miles": 0.621371, "kg_to_pounds": 2.20462}
CURRENCY_RATES = {
    ("USD","INR"): 83.0, ("INR","USD"): 1/83.0,
    ("EUR","INR"): 90.0, ("INR","EUR"): 1/90.0,
    ("USD","EUR"): 0.92, ("EUR","USD"): 1/0.92,
}

def read_number(prompt):
    """Read a number and keep asking if input is invalid."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Enter a number such as 12 or 3.5.")

def add(a,b): return a+b
def subtract(a,b): return a-b
def multiply(a,b): return a*b

def divide(a,b):
    """Return None instead of dividing by zero."""
    return None if b == 0 else a/b

def km_to_miles(km): return km * CONVERSION_FACTORS["km_to_miles"]
def celsius_to_fahrenheit(c): return c * 9/5 + 32
def kg_to_pounds(kg): return kg * CONVERSION_FACTORS["kg_to_pounds"]

def convert_currency(amount, source, target):
    """Convert using a supported illustrative fixed rate."""
    rate = CURRENCY_RATES.get((source.upper(), target.upper()))
    return None if rate is None else amount * rate

def unit_menu():
    print("\\n1. Kilometres to miles\\n2. Celsius to Fahrenheit\\n3. Kilograms to pounds")
    choice=input("Choose conversion (1-3): ").strip()
    value=read_number("Enter value: ")
    if choice=="1": print(f"{value:g} km = {km_to_miles(value):.4f} miles")
    elif choice=="2": print(f"{value:g} C = {celsius_to_fahrenheit(value):.2f} F")
    elif choice=="3": print(f"{value:g} kg = {kg_to_pounds(value):.4f} pounds")
    else: print("Invalid conversion choice.")

def currency_menu():
    print("\\nSupported demo pairs: USD-INR, INR-USD, EUR-INR, INR-EUR, USD-EUR, EUR-USD")
    source=input("From currency: ").strip().upper()
    target=input("To currency: ").strip().upper()
    amount=read_number("Enter amount: ")
    result=convert_currency(amount,source,target)
    if result is None: print("Currency pair not supported.")
    else:
        print(f"{amount:.2f} {source} = {result:.2f} {target}")
        print("Demo rate only; this is not a live exchange quote.")

def main():
    while True:
        print("\\n====== INTERACTIVE CALCULATOR ======")
        print("1. Add\\n2. Subtract\\n3. Multiply\\n4. Divide")
        print("5. Unit converter\\n6. Currency converter\\n7. Quit")
        choice=input("Choose an option (1-7): ").strip()
        if choice in {"1","2","3","4"}:
            a=read_number("First number: "); b=read_number("Second number: ")
            if choice=="1": result=add(a,b)
            elif choice=="2": result=subtract(a,b)
            elif choice=="3": result=multiply(a,b)
            else:
                result=divide(a,b)
                if result is None:
                    print("Cannot divide by zero."); continue
            print("Result:",result)
        elif choice=="5": unit_menu()
        elif choice=="6": currency_menu()
        elif choice=="7":
            print("Thank you for using the calculator. Goodbye!")
            break
        else: print("Invalid choice. Select a number from 1 to 7.")

if __name__ == "__main__":
    main()
