# Ask the cost and pax or count for three separate items
item_cost_1 = input("Please enter a number for cost 1:")  # Let the user enter a number
item_count_1 = input("Please enter a number for count 1:")  # Let the user enter a number

item_cost_2 = input("Please enter a number for cost 2:")  # Let the user enter a number
item_count_2 = input("Please enter a number for count 2:")  # Let the user enter a number

item_cost_3 = input("Please enter a number for cost 2:")  # Let the user enter a number
item_count_3 = input("Please enter a number for count 2:")  # Let the user enter a number

# Calculate the total
total = int(item_cost_1) * int(item_count_1) + int(item_cost_2) * int(item_count_2)  + int(item_cost_3) * int(item_count_3)
print("-"*30)
print("Total:", total)
print("-"*30)