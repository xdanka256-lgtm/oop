
class PowerNumber:
    def __init__(self, base, exponent):
        self.base = base
        self.exponent = exponent

    def calculate(self):
        return self.base**self.exponent

class NumberFactory:
    def __init__(self):
        self.numbers = {}

    def get_number(self, base, exponent):
        key = (base, exponent)
        if key not in self.numbers:
            self.numbers[key] = PowerNumber(base,exponent)

        return self.numbers[key]

