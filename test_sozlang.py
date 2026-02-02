#!/usr/bin/env python3
"""
Unit tests for SozLang interpreter
"""

import unittest
from sozlang import SozLangInterpreter, SozLangError


class TestSozLangInterpreter(unittest.TestCase):
    """Test cases for SozLang interpreter"""
    
    def setUp(self):
        """Set up a fresh interpreter for each test"""
        self.interpreter = SozLangInterpreter()
    
    def test_variable_assignment_integer(self):
        """Test integer variable assignment"""
        code = "soz x = 10"
        self.interpreter.execute(code)
        self.assertEqual(self.interpreter.variables['x'], 10)
    
    def test_variable_assignment_float(self):
        """Test float variable assignment"""
        code = "soz price = 99.99"
        self.interpreter.execute(code)
        self.assertEqual(self.interpreter.variables['price'], 99.99)
    
    def test_print_variable(self):
        """Test printing a variable"""
        code = """
soz x = 42
print x
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['42'])
    
    def test_print_number(self):
        """Test printing a number directly"""
        code = "print 100"
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['100'])
    
    def test_arithmetic_addition(self):
        """Test addition operation"""
        code = """
soz a = 10
soz b = 5
soz c = a + b
print c
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['15'])
    
    def test_arithmetic_subtraction(self):
        """Test subtraction operation"""
        code = """
soz a = 20
soz b = 8
soz c = a - b
print c
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['12'])
    
    def test_arithmetic_multiplication(self):
        """Test multiplication operation"""
        code = """
soz a = 6
soz b = 7
soz c = a * b
print c
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['42'])
    
    def test_arithmetic_division(self):
        """Test division operation"""
        code = """
soz a = 20
soz b = 4
soz c = a / b
print c
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['5.0'])
    
    def test_complex_expression(self):
        """Test complex arithmetic expression"""
        code = """
soz result = (10 + 5) * 2
print result
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['30'])
    
    def test_comments(self):
        """Test that comments are ignored"""
        code = """
# This is a comment
soz x = 10
# Another comment
print x
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['10'])
    
    def test_empty_lines(self):
        """Test that empty lines are handled"""
        code = """
soz x = 5

print x
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['5'])
    
    def test_multiple_prints(self):
        """Test multiple print statements"""
        code = """
soz a = 1
soz b = 2
print a
print b
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['1', '2'])
    
    def test_undefined_variable_error(self):
        """Test error when using undefined variable"""
        code = "print undefined_var"
        with self.assertRaises(SozLangError):
            self.interpreter.execute(code)
    
    def test_invalid_syntax_error(self):
        """Test error on invalid syntax"""
        code = "invalid command"
        with self.assertRaises(SozLangError):
            self.interpreter.execute(code)
    
    def test_invalid_assignment_error(self):
        """Test error on invalid assignment"""
        code = "soz x"
        with self.assertRaises(SozLangError):
            self.interpreter.execute(code)
    
    def test_calculator_example(self):
        """Test the calculator example"""
        code = """
# Simple calculator
soz price = 100
soz tax = 15
soz total = price + tax
print total

soz discount = 10
soz final_price = total - discount
print final_price
"""
        output = self.interpreter.execute(code)
        self.assertEqual(output, ['115', '105'])


if __name__ == '__main__':
    unittest.main()
