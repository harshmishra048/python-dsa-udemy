# :=
# walrus operater are used to assign values to variables as part of a larger expression.

available_sizes = ["small", "big", "medium", "extra-large" ]

if (required_size := input("enter your cup size that you want : ")) in available_sizes:
    print(f"your {required_size} chai cup is here")
else:
    print("invalid chai cup")
