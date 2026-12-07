from abc import ABC, abstractmethod

class Node(ABC):
    def __init__(self, value):
        self.value = value
    def sum(self):
        total = 0
        stack = [self]
        while stack:
            node = stack.pop()
            total += node.value
            if isinstance(node, Branch):
                stack.extend(node.children)

        return total
    @abstractmethod
    def all_leaves_even(self):
        pass

class Leaf(Node):
    def all_leaves_even(self):
        return self.value%2==0

class Branch(Node):
    def all_leaves_even(self):
        for child in self.children:
            if not child.all_leaves_even():
                return False
        return True

    def __init__(self, value):
        super().__init__(value)
        self.children = []
    def add(self, child):
        self.children.append(child)