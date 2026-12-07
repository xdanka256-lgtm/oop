from flyweight import NumberFactory

factory = NumberFactory()

x = factory.get_number(2,100)
y = factory.get_number(5,5)
z = factory.get_number(10,3)
l = factory.get_number(5,5)

print(x.calculate())
print(y.calculate())
print(z.calculate())
print(l.calculate())

print(y is l)
print(len(factory.numbers))