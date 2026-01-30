def calculate_cupBill(cups, price_perCup):
    price = cups * price_perCup
    print(f'you have taken {cups} cups of chai which costs {price} rupees')

calculate_cupBill(5 , 20)


# when we use the returns we have to do that is such a way or we call it by holding in another variable 
def calculate_cupBill(cups, price_perCup):
    return cups * price_perCup

my_bill = calculate_cupBill(12,5)
print(my_bill)
print("the order for table 2 is :" , calculate_cupBill(10 , 150))