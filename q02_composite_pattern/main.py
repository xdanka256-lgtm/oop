from composite import Leaf, Branch

root = Branch(5)

branch1 = Branch(3)
branch2 = Branch(6)

branch1.add(Leaf(2))
branch1.add(Leaf(4))

branch2.add(Leaf(8))
branch2.add(Leaf(10))

root.add(branch1)
root.add(branch2)

print("Total", root.sum())
print("All leaves even:", root.all_leaves_even())

print('-'*50)

branch1.add(Leaf(7))
print("Total", root.sum())
print("All leaves even:", root.all_leaves_even())
