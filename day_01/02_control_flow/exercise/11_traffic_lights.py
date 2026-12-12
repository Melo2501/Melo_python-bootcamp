# Ask the user input for a color
color_input = input("Please enter traffic light color: ")

# TODO: Print the following depending on the color input
if "green" == color_input: # "green"   -> print "Go"
    print("Go")
elif "yellow" == color_input: # "yellow"  -> print "Wait..."
    print("Wait")
elif "red" == color_input: # "red"     -> print "Stop"
    print("Stop")
else:
    print("Malfunction!")
    print("That's not a valid traffic light color!")