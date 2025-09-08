# Unit & Currency Converter (Tkinter + PyTest)

Simple desktop app to convert **Temperature**, **Distance**, **Mass**, and **Currency** with a custom Tkinter UI.  
Backed by a small conversion engine that normalises values through a **base unit** per measure.

## Features
- Measurments:
    - Temperature: Celsius, Fahrenheit, Kelvin
    - Distance: Metres, Miles, Kilometres, Inches, Feet, Yard
    - Mass: Kilogram, Gram, Pound
    - Currency: Pounds, US Dollars, AUS Dollars, Euros
- Dictionary style indexing for measurments allows for any conversion or conversion type to be added
- Rounding: non-currency values to **3 dp**; currency to **2 dp** (string with trailing zero, e.g., `7.40`)
- Customtkinter UI for clean design and easy usability
- Recent History management using JSON
- Tested with **pytest** (only Backend)

## Quickstart

```bash
# 1) Install dependencies
pip install -r requirements.txt

# 2) Run the app
python -m app.main
# (or) python app/main.py
```
