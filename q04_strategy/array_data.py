
class ArrayData:
    def __init__(self, numbers, strategy):
        self.numbers = numbers
        self.strategy = strategy

    def get_size(self):
        return len(self.numbers)

    def count_positives(self):
        count = 0
        for i in self.numbers:
            if i > 0:
                count += 1
        return count

    def count_negatives(self):
        count = 0
        for i in self.numbers:
            if i < 0:
                count += 1
        return count

    def get_average(self):
        if not self.numbers:
            return 0

        return sum(self.numbers) / len(self.numbers)

    def set_strategy(self,strategy):
        self.strategy = strategy

    def apply_strategy(self):
        self.numbers = self.strategy.execute(self.numbers)