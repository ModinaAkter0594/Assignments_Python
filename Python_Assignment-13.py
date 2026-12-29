import re

email = "mohonaAkter@gmail.com"
phone = "01234567890"

if re.match(r"^[\w.-]+@[\w.-]+\.\w+$", email):
    print("Valid Email")
else:
    print("Invalid Email")

if re.match(r"^01[3-9]\d{8}$", phone):
    print("Valid phone number")
else:
    print("Invalid Phone Number")
