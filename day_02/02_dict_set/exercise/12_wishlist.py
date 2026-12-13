# TODO: Fill in the details of the item you plan to buy
orders = {
    "Name": "Laptop",
    "Info": "Latest ios",
    "Price" : 40000.0,
    "Stock" : 15
}

# TODO: Print the item details in the following format:
"""
Order:
	Name: item name
	Info: item info
	...
"""
print("Order:")
for order, item in orders.items():
    print(f"\t{order} : {item}")