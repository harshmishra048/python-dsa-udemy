snack = input("enter your preferred snack : ").lower()

# print(f"user says: {snack}")

if (snack == "cookies" or snack == "samosa"):
    print(f"your {snack} is confirmed")
else:
    print(f"your order is canceled because {snack} is not available")