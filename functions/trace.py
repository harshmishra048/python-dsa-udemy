def add_gst(price , gst):
    return price * (100 + gst)/100

order = [98 , 785 , 453 , 22]

for items in order:
    print(add_gst(items , 18))
    