print("{0:<10}".format("Python"))
print("{0:>10}".format("Python"))
print("{0:^10}".format("Python"))

print("{0:*^10}".format("Python"))

print("{0:10}".format("Python"))
print("{0:15}".format("Python"))




name = 'Karlie'

print("Hello {name}")                    # Hello {name}
print("hello {}".format(name))           # hello Karlie
print("{:10}".format(name))              # Karlie


value = 99

print("The value is {}".format(value))   # The value is 99
print("The value is {:15,d}".format(value))  # The value is            99
print("The value is {:<12,d}".format(value)) # The value is 99
print("The value is {:>12,d}".format(value)) # The value is           99
print("The value is {:^12,d}".format(value)) # The value is      99


value = 65.4321

print("The value is {:.2f}".format(value))   # The value is 65.43
print("The value is {:8,.2f}".format(value)) # The value is    65.43


value = 987654.129

print("The value is {:,.2f}".format(value))  # The value is 987,654.13


value = 9876543210

print("The value is {:,d}".format(value))    # The value is 9,876,543,210