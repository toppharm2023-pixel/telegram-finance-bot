# telegram-finance-bot

A Telegram bot with SozLang - a simple programming language for financial calculations.

## SozLang

SozLang is a minimal programming language designed for simple financial calculations and bot commands. It features:

- Simple variable declarations with the `soz` keyword
- Basic arithmetic operations (+, -, *, /)
- Print statements for output
- Comments starting with `#`

### Quick Start

Run a SozLang program:

```bash
python3 sozlang.py examples/hello.soz
```

### Example Program

```sozlang
# Simple calculator
soz price = 100
soz tax = 15
soz total = price + tax
print total  # Outputs: 115
```

See [SOZLANG.md](SOZLANG.md) for complete language documentation.

### Testing

Run the test suite:

```bash
python3 test_sozlang.py
```

## Project Structure

- `sozlang.py` - SozLang interpreter implementation
- `test_sozlang.py` - Unit tests for the interpreter
- `examples/` - Example SozLang programs
- `SOZLANG.md` - Complete language specification

## License

makon
