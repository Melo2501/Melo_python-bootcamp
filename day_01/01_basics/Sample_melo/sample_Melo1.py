email_input = input("Enter your email address: ")
email_input_new = email_input.endswith("@gmail.com")
email_input_new1 = email_input.replace(",","").replace(" ", "")
# TODO: If valid gmail address
if email_input_new1:
    print(f"|{email_input_new1}|")
    print("This is a valid gmail address")
  # TODO: Else
else:
    print("This is NOT a valid gmail address")