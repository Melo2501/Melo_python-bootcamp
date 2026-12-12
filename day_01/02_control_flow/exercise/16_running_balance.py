total = 0
running = True
while running:
    command = input("Provide command: ")


    if command == "add":
        number = input("Please Provide a number: ")
        total += int(number)
        print("Total: ", total)
        # TODO: Ask for number
        # TODO: Add that number to the total
        # TODO: Print the current total
        pass
    if command == "sub":
        number = input("Please Provide a number: ")
        total -= int(number)
        print("Total: ", total)
        # TODO: Ask for number
        # TODO: Add that number to the total
        # TODO: Print the current total
        pass
    elif command == "exit":
        running = False
