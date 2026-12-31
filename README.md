# Simple Calculator
This is a basic calculator written in Python.

# Features:
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Power (^)
- Modulo (%)
- Integer Division (//)
- Square Root (sqrt)

# Technologies:
- Python 3.12
- Math Library

--------------------------------------------------------------------------------------

# GUI Calculator:
This is an advanced calculator with a graphical user interface (GUI) built using Python and Tkinter.  
It improves upon the basic version by offering a cleaner layout and extra functionality.

# Features:
- Basic arithmetic operations:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)
  - Square Root (√)
  - Modulo / remainder (%)
  - Clear (C)
  - Decimal point (.)
  - Equals (=)
  - Toggle Sign (±) *(UI only – not yet functional)*


# How It Works:
- Numbers and operators are entered via GUI buttons.
- `math.sqrt()` is used for calculating square roots.
- The layout is built using frames to mimic a standard calculator style.


# Technologies:
- Python 3.12
- Tkinter
- Math Library

## Run locally

Python 3.12 (or a compatible Python 3 version) is required. From the repository root:

```bash
python3 calculator.py
python3 GUI_Calculator.py
python3 -m unittest discover -s tests -v
```

The GUI requires Tkinter. Arithmetic expressions support numeric literals, parentheses and basic operators without executing Python code. Invalid expressions display an error. The `%` operator returns the remainder, not a percentage conversion.

# Author
Mansoureh Fahimi
