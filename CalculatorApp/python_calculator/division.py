from operation import Operation

class Division(Operation):
    def execute(self, a, b):
        if b == 0:
            return float('nan')
        return a / b
