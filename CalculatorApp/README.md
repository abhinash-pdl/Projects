# Simple Calculator

A basic calculator built as part of a Software Design and Architecture lab. The idea was to take a UML class diagram and actually turn it into working code — first in Java, then also in Python.

## What it does

- Addition, subtraction, multiplication, division
- Decimal point
- Clear entry (CE) and clear all (AC)
- Chained operations (like 2 + 3 + 4)
- Shows the previous number and operator on a small line above the main screen
- Basic error handling (like dividing by zero)

No colors, no fancy design — just a plain, simple calculator that works.


### Python version

You need Python 3 and tkinter (on Arch: `sudo pacman -S tk`).

```bash
cd python_calculator
python3 calculator_app.py
```

A window will pop up with buttons and a screen. Click away.

## Project layout

```
calculator.mdj        # The original UML diagram file
python_calculator/    # Python source files
```

