from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def execute(self, numbers):
        pass

class SortStrategy(Strategy):
    def execute(self, numbers):
        return sorted(numbers)

class MultiplyStrategy(Strategy):
    def execute(self, numbers):
        result = []
        for number in numbers:
            result.append(number * 2)
        return result
