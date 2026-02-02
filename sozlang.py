#!/usr/bin/env python3
"""
SozLang - A simple language interpreter for finance bot commands
"""

import re
from typing import Any, Dict, List, Union


class SozLangError(Exception):
    """Base exception for SozLang errors"""
    pass


class SozLangInterpreter:
    """
    SozLang Interpreter
    
    A minimal language implementation with support for:
    - Variables (soz x = 10)
    - Arithmetic operations (+, -, *, /)
    - Print statements (print x)
    - Comments (# this is a comment)
    """
    
    def __init__(self):
        self.variables: Dict[str, Any] = {}
        self.output: List[str] = []
    
    def execute(self, code: str) -> List[str]:
        """
        Execute SozLang code and return output
        
        Args:
            code: String containing SozLang code
            
        Returns:
            List of output strings
        """
        self.output = []
        lines = code.strip().split('\n')
        
        for line_num, line in enumerate(lines, 1):
            line = line.strip()
            
            # Skip empty lines and comments
            if not line or line.startswith('#'):
                continue
            
            try:
                self._execute_line(line)
            except Exception as e:
                raise SozLangError(f"Error on line {line_num}: {str(e)}")
        
        return self.output
    
    def _execute_line(self, line: str):
        """Execute a single line of SozLang code"""
        
        # Variable assignment: soz x = 10
        if line.startswith('soz '):
            self._assign_variable(line[4:])
        
        # Print statement: print x
        elif line.startswith('print '):
            self._print_value(line[6:])
        
        else:
            raise SozLangError(f"Unknown command: {line}")
    
    def _assign_variable(self, expr: str):
        """Handle variable assignment"""
        match = re.match(r'(\w+)\s*=\s*(.+)', expr)
        if not match:
            raise SozLangError(f"Invalid assignment: {expr}")
        
        var_name, value_expr = match.groups()
        value = self._evaluate_expression(value_expr)
        self.variables[var_name] = value
    
    def _print_value(self, expr: str):
        """Handle print statement"""
        value = self._evaluate_expression(expr)
        self.output.append(str(value))
    
    def _evaluate_expression(self, expr: str) -> Union[int, float, str]:
        """Evaluate an expression (variable, number, or arithmetic)"""
        expr = expr.strip()
        
        # Try to evaluate as a number
        try:
            if '.' in expr:
                return float(expr)
            return int(expr)
        except ValueError:
            pass
        
        # Check if it's a variable
        if expr in self.variables:
            return self.variables[expr]
        
        # Try to evaluate as arithmetic expression
        # Replace variables with their values
        eval_expr = expr
        for var_name, value in self.variables.items():
            eval_expr = re.sub(r'\b' + var_name + r'\b', str(value), eval_expr)
        
        # Safely evaluate simple arithmetic
        # Only allow numbers and basic operators
        if re.match(r'^[\d\s\+\-\*\/\(\)\.]+$', eval_expr):
            try:
                # Use eval but with a restricted namespace for safety
                result = eval(eval_expr, {"__builtins__": {}}, {})
                return result
            except (ValueError, SyntaxError, ZeroDivisionError) as e:
                raise SozLangError(f"Invalid arithmetic expression: {eval_expr} ({str(e)})")
        
        raise SozLangError(f"Cannot evaluate expression: {expr}")


def main():
    """Main entry point for SozLang interpreter"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python3 sozlang.py <filename.soz>")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        with open(filename, 'r') as f:
            code = f.read()
        
        interpreter = SozLangInterpreter()
        output = interpreter.execute(code)
        
        for line in output:
            print(line)
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)
    except SozLangError as e:
        print(f"SozLang Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
