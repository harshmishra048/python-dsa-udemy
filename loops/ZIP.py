# zip is used to combine two or more lists into a single list of tuples

names = ["harsh", "aneesh", "ashish", "gaurav", "sudeep"]
amount= [1000, 2000, 3000, 4000, 5000]

for name , amount in zip(names, amount):
    print(f"{name} has to pay {amount} rupees")