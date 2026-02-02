# SozLang Language Specification

## Overview

SozLang is a minimal programming language designed for simple financial calculations and bot commands. The name "Soz" comes from the Turkish word for "word" and represents a simple, expressive language.

## Syntax

### Comments
Lines starting with `#` are comments and are ignored by the interpreter.

```sozlang
# This is a comment
```

### Variable Declaration
Variables are declared using the `soz` keyword followed by the variable name, equals sign, and value.

```sozlang
soz x = 10
soz price = 99.99
soz total = price + tax
```

### Print Statement
The `print` keyword is used to output values to the console.

```sozlang
print x
print price
print total
```

### Expressions
SozLang supports basic arithmetic expressions:
- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Parentheses for grouping: `(` and `)`

```sozlang
soz result = (10 + 5) * 2
print result  # Outputs: 30
```

## Data Types

Currently, SozLang supports:
- **Integers**: Whole numbers (e.g., 42, -10, 0)
- **Floats**: Decimal numbers (e.g., 3.14, -0.5, 99.99)

## Example Programs

### Hello World
```sozlang
# Hello World in SozLang
soz message = 42
print message
```

### Calculator
```sozlang
# Simple calculator
soz price = 100
soz tax = 15
soz total = price + tax
print total

soz discount = 10
soz final_price = total - discount
print final_price
```

## Running SozLang Programs

To run a SozLang program:

```bash
python3 sozlang.py examples/hello.soz
```

## Language Features

### Current Features
- Variable assignment with `soz` keyword
- Arithmetic expressions
- Print statements
- Comments
- Integer and floating-point numbers

### Future Enhancements
- String variables and operations
- Conditional statements (if/else)
- Loops (while/for)
- Functions
- Input/output operations
- Integration with Telegram bot commands

## Error Handling

The interpreter will report errors with line numbers when:
- Invalid syntax is used
- Undefined variables are referenced
- Invalid expressions are encountered

Example error:
```
SozLang Error: Error on line 3: Cannot evaluate expression: undefined_var
```
