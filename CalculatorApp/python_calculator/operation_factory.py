from addition import Addition
from subtraction import Subtraction
from multiplication import Multiplication
from division import Division
from modulo import Modulo

class OperationFactory:
    def get_operation(self, sym):
        if sym == '+':
            return Addition()
        elif sym == '-':
            return Subtraction()
        elif sym == '*':
            return Multiplication()
        elif sym == '/':
            return Division()
        elif sym == '%':
            return Modulo()
        else:
            return None
