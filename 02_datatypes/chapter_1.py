# understanding the concept of immutability in python
# integers are immutable data types in python
# whenever we change the value of an integer variable
# a new integer object is created in memory

sugar_amount = 2
print(f"the sugar amount = {sugar_amount} teaspoons")

sugar_amount = 12
print(f"the sugar amount = {sugar_amount} teaspoons")

print(f"the id of 2: {id(2)}")
print(f"the id of 12: {id(12)}")