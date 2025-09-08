# app/constants.py
import tkinter as tk  # only if you need tk constants elsewhere; otherwise remove

POUND_TO_DOLL = 1.35
DOLL_TO_POUND = 0.74
POUND_TO_EURO = 1.16
EURO_TO_POUND = 0.87
POUND_TO_AUS = 2.06
AUS_TO_POUND = 0.48
POUND_TO_JPY = 199.03
JPY_TO_POUND = 0.0050

measure_options = ["","Temperature", "Currency", "Distance"]
temp_options = ["","Celsius", "Fahrenheit", "Kelvin"]
currency_options = ["","Pounds (£)", "Dollars ($)"]
distance_options = ["","Miles", "Kilometres"]

# New Stores
unit_stores = {
    "": {},
    "Temperature": {"": {}, "Celsius": {"symbol": "°C", 
                                        "to_base": lambda x: x, 
                                        "from_base": lambda x: x}, 
                            "Fahrenheit": {"symbol": "°F", 
                                           "to_base": lambda f: (f - 32) * 5/9,
                                           "from_base": lambda c: (c * 9/5) + 32}, 
                            "Kelvin": {"symbol": "K",
                                       "to_base": lambda k: k - 273.15,
                                        "from_base": lambda c: c + 273.15}
                                        },
    "Distance": {"": {}, "Metres": {"symbol": "m",
                                    "to_base": lambda x: x, 
                                    "from_base": lambda x: x}, 
                         "Miles": {"symbol": "mi",
                                   "to_base": lambda mi: mi * 1609.34,
                                   "from_base": lambda m: m / 1609.34}, 
                         "Kilometres": {"symbol": "km",
                                        "to_base": lambda km: km * 1000,
                                        "from_base": lambda m: m / 1000},
                         "Inches": {"symbol": "in",
                                    "to_base": lambda inch: inch / 39.37,
                                    "from_base": lambda m: m * 39.37},
                         "Feet": {"symbol": "ft",
                                    "to_base": lambda ft: ft / 3.281,
                                    "from_base": lambda m: m * 3.281},
                         "Yard": {"symbol": "yd",
                                    "to_base": lambda yd: yd * 0.9144,
                                    "from_base": lambda m: m / 0.9144}
                                        },
    "Currency": {"": {}, "Pounds": {"symbol": "£",
                                    "to_base": lambda x:x,
                                    "from_base": lambda x:x}, 
                         "Dollar (US)": {"symbol": "$",
                                     "to_base": lambda d:d * DOLL_TO_POUND,
                                     "from_base": lambda d:d * POUND_TO_DOLL}, 
                         "Euros": {"symbol": "€",
                                   "to_base": lambda e:e * EURO_TO_POUND,
                                   "from_base": lambda e:e * POUND_TO_EURO},
                         "Dollar (AUS)": {"symbol": "$",
                                          "to_base": lambda d:d * AUS_TO_POUND,
                                          "from_base": lambda d:d * POUND_TO_AUS},
                         "Yen": {"symbol": "¥",
                                          "to_base": lambda d:d * JPY_TO_POUND,
                                          "from_base": lambda d:d * POUND_TO_JPY}           
                                        },
    "Mass": {"": {}, "Kilogram": {"symbol": "kg", 
                                        "to_base": lambda x: x, 
                                        "from_base": lambda x: x}, 
                     "Gram": {"symbol": "g", 
                                        "to_base": lambda g: g / 1000,
                                        "from_base": lambda g: g * 1000}, 
                     "Pound": {"symbol": "lb",
                                       "to_base": lambda p: p / 2.205,
                                       "from_base": lambda p: p * 2.205}
                                        },
}

# UI Colours
BG_COLOUR = "#F9FAFB"
TITLE_COLOUR = "#1E3A8A"
BUT1_COLOUR = "#F97316"
BODY_COLOUR = "#6B7280"
HOVER_COLOUR = "#3B82F6"
TEXT_COLOUR = "#111827"
CARD_COLOUR = "#E5E7EB"




