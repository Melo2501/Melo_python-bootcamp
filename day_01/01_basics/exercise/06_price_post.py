# Price notification template
price_notification = "The price of {} is ${}."

# TODO: Post: Latte ($3.5)
price_new = price_notification.format("Latte", "$3.5")
print(price_new)

# TODO: Post: Espresso ($2.75)
price_new1 = price_notification.format("Espresso", "$2.75")
print(price_new1)

# TODO: Post: Cappuccino ($4.0)
price_new2 = price_notification.format("Capuccino", "$4.0")
print(price_new2)