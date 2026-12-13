# TODO: Fill in the details of the items you plan to buy
def print_order(order):
    print("Order:")
    for key, value in order.items():
        print(f"\t{key} : {value}")

def print_orders(orders):
    for order in orders:
        print_order(order)

wishlist = [
    {
    "Name": "Laptop",
    "Info": "Latest ios",
    "Price" : 40000.0,
    "Stock" : 15
    },
    {
     "Name": "Smartphone",
     "Info": "Latest model",
     "Price": 15000.0,
    "Stock" : 25
    }
]

# TODO: Print the item details in the following format (for each item):
"""
Order:
	Name: item name
	Info: item info
	...
"""

print_orders(wishlist)