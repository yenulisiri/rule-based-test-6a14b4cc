import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_positive_and_negative_floats(self):
        result = self.calculator.add(5.0, -2.5)
        self.assertEqual(result, 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_floats(self):
        result = self.calculator.subtract(-10.5, -5.2)
        self.assertEqual(result, -5.3)
        self.assertEqual(self.calculator.getResult(), -5.3)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_float(self):
        result = self.calculator.multiply(2.5, -4.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_float_by_positive_float(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear_result(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '6'])
    @patch('builtins.print')
    def test_add_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('2.5 + 3.7 = 6.2')

    @patch('builtins.input', side_effect=['2', '10.5', '5.2', '6'])
    @patch('builtins.print')
    def test_subtract_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('10.5 - 5.2 = 5.3')

    @patch('builtins.input', side_effect=['3', '2.5', '4.0', '6'])
    @patch('builtins.print')
    def test_multiply_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('2.5 * 4.0 = 10.0')

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('builtins.print')
    def test_divide_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('10.0 / 2.0 = 5.0')

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Calculator cleared. Result is 0.0')

    @patch('builtins.input', side_effect=['4', '10.0', '0', '6'])
    @patch('builtins.print')
    def test_divide_by_zero_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Error: Cannot divide by zero')
    
    @patch('builtins.input', side_effect=['1', 'abc', '2.0', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Invalid input. Please enter a floating-point number.')

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_menu_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice. Please try again.")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

if __name__ == '__main__':
    unittest.main()