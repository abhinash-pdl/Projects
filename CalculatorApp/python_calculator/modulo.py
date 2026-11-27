from operation import Operation

class Modulo(Operation):
    def execute(self, a, b):
        if b == 0:
            return float('nan')
        return a % b
