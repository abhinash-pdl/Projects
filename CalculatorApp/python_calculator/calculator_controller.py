from operation_factory import OperationFactory
import math

class CalculatorController:
    def __init__(self):
        self.factory = OperationFactory()
        self.ui = None
        self.current_input = ""
        self.first_operand = 0
        self.current_operator = None
        self.new_entry = True

    def on_digit_pressed(self, digit):
        if self.new_entry:
            self.current_input = ""
            self.new_entry = False
        self.current_input += digit
        self.ui.update_display(self.current_input)

    def on_decimal_pressed(self):
        if self.new_entry:
            self.current_input = "0"
            self.new_entry = False
        if "." not in self.current_input:
            self.current_input += "."
        self.ui.update_display(self.current_input)

    def on_operator_pressed(self, op_symbol):
        op = self.factory.get_operation(op_symbol)
        if op is None:
            self.ui.show_error("Unknown operator: " + op_symbol)
            return

        if self.current_input != "":
            try:
                value = float(self.current_input)
                if self.current_operator is not None:
                    result = self.current_operator.execute(self.first_operand, value)
                    if math.isnan(result):
                        self.ui.show_error("Cannot divide by zero")
                        self.reset()
                        self.ui.update_display("0")
                        self.ui.update_preview("")
                        return
                    self.first_operand = result
                    self.ui.update_display(self.format_result(result))
                else:
                    self.first_operand = value
            except ValueError:
                self.ui.show_error("Invalid number")
                return
            self.current_input = ""
        elif self.first_operand == 0 and self.current_operator is None:
            self.current_operator = op
            self.new_entry = True
            return

        self.current_operator = op
        self.ui.update_preview(self.format_result(self.first_operand) + " " + op_symbol)
        self.ui.update_display("0")
        self.new_entry = True

    def calculate_result(self):
        if self.current_operator is None or self.current_input == "":
            return
        try:
            second_operand = float(self.current_input)
            result = self.current_operator.execute(self.first_operand, second_operand)
            if math.isnan(result):
                self.ui.show_error("Cannot divide by zero")
                self.reset()
                self.ui.update_display("0")
                self.ui.update_preview("")
                return
            self.first_operand = result
            self.current_input = ""
            self.current_operator = None
            self.new_entry = True
            self.ui.update_display(self.format_result(result))
            self.ui.update_preview("")
        except ValueError:
            self.ui.show_error("Invalid number")

    def clear_all(self):
        self.reset()
        self.ui.update_display("0")
        self.ui.update_preview("")

    def clear_entry(self):
        self.current_input = ""
        self.new_entry = True
        self.ui.update_display("0")

    def reset(self):
        self.current_input = ""
        self.first_operand = 0
        self.current_operator = None
        self.new_entry = True

    @staticmethod
    def format_result(value):
        if value == int(value):
            return str(int(value))
        return str(value)
