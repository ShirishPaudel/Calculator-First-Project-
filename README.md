# Tkinter Calculator

A simple calculator application made using Python 3.11 and Tkinter.  
This project supports basic arithmetic operations, brackets, powers, and follows operator precedence manually without using the math library and Python's `eval()` function.

---

## Features

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`X`)
- Division (`/`)
- Power (`^`)
- Bracket support `()`
- Backspace button
- Clear screen button
- Syntax error detection
- Basic GUI built with Tkinter

---

## Preview

Example calculations:

```text
5+3X2
(2+3)^2
10/2+5
```

---

## Technologies Used

- Python 3.11
- Tkinter

---

## How It Works

The calculator:

1. Takes user input from the GUI buttons
2. Stores the expression as a string
3. Checks for syntax errors
4. Separates operators and numbers manually
5. Solves expressions following operator priority:
6. Handles brackets recursively

---

## Project Structure

```text
calculator.py
README.md
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/tkinter-calculator.git
```

### 2. Open the project folder

```bash
cd tkinter-calculator
```

### 3. Run the program

```bash
python calculator.py
```

---

## Learning Purpose

This project was created to practice:

- Python functions
- GUI development
- String manipulation
- Expression parsing
- Operator precedence
- Recursion
- Tkinter widgets

---

## Future Improvements

Possible upgrades:

- Better UI design
- Keyboard input support
- History panel
- Scientific calculator functions
- Negative number handling improvements
- Decimal validation
- Better error messages

---

## Screenshots

Add screenshots here after uploading images to GitHub.

Example:

```md
![Calculator Screenshot](images/calculator.png)
```

---

## Author

Made by Shirish Paudel

---

## License

This project is open source and free to use.
