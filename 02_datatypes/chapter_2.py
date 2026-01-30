# understanding the concept of mutability in python
# lists are mutable data types in python
# whenever we change the contents of a list
# the same list object is modified in memory

spices_mix = set()
print(f"the spices mix = {id(spices_mix)}")
spices_mix.add("cardamom")
spices_mix.add("ginger")
print(f"the spices mix = {id(spices_mix)}")