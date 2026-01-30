order_amount = int(input("enter the order amount : "))

# print(f"order amount {type(order_amount)} ") 

delivery_charge = print("delivery charge is free") if order_amount > 300 else print("you have to pay 30 rupees for the delivery")

# delivery_charge = 0 if order_amount > 300 else 30     this is the exact code written above