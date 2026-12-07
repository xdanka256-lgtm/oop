from array_data import ArrayData
from strategy import SortStrategy, MultiplyStrategy

data = ArrayData([10,5,-5,-8,4,5,0,-9,5,6,0], SortStrategy())

print(data.numbers)

data.apply_strategy()

print(data.numbers)

data.set_strategy(MultiplyStrategy())
data.apply_strategy()

print(data.numbers)

print("Array Size:", data.get_size())
print("Positive Numbers:", data.count_positives())
print("Negative Numbers:", data.count_negatives())
print("Average is:", data.get_average())
