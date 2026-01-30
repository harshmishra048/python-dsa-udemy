flavours = ["ginger", "out of stocks","lemon", "discontinued", "tulsi"]

for flavour in flavours:
    if flavour == "out of stocks":
        continue
    if flavour == "discontinued":
        break
    print(f"{flavour} item found")

print(f"outside of the loop")
