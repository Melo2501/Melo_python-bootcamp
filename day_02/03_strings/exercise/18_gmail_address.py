# Ask the user for an input
email_input = input("Enter your email address: ")
email_input_new = email_input.endswith("@gmail.com")
# TODO: If valid gmail address
if email_input_new:
    print("This is a valid gmail address")
  # TODO: Else
else:
    print("This is NOT a valid gmail address")
