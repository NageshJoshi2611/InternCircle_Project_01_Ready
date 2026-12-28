# InternCircle Project 01 — Interactive Calculator & Unit Converter
**Student:** Nagesh Subhash Joshi

## Features
- Addition, subtraction, multiplication and division.
- Division-by-zero protection.
- Kilometres to miles, Celsius to Fahrenheit, kilograms to pounds.
- Demonstration currency conversion: USD/INR, EUR/INR and USD/EUR in both directions.
- Repeating menu and numeric input validation using `while` and `try/except`.

## Run
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Run `python calculator.py`.
4. Choose option 7 to quit.

## Currency rate warning
Currency rates are fixed illustrative values stored in `CURRENCY_RATES`. They are not live exchange rates and must not be used for financial transactions.

## Suggested tests
- Add 12 and 8 → 20
- Subtract 12 and 8 → 4
- Multiply 12 and 8 → 96
- Divide 12 by 3 → 4
- Divide by zero → friendly warning
- Enter letters at a number prompt → asks again
- 10 km → about 6.2137 miles
- 0 Celsius → 32 Fahrenheit
- 2 kg → about 4.4092 pounds
- 10 USD to INR → 830 INR using the sample rate

## InternCircle submission
Upload `calculator.py` to a GitHub repository or Google Drive folder. Set sharing to **Anyone with the link — Viewer** and paste that HTTPS share URL in the InternCircle **Link to your work** field. Do not paste a local `file:///` path. Add a short note describing the conversions. A screenshot of a real program run is optional.
