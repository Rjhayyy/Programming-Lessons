customer = {
    "name": "Rjhay Garcia",
    "age": 22,
    "is_member": False
}

customer["name"] = "Josephine Garcia" #Changes the Value of the dictionary
customer["birthday"] = "Apr 19 1983"
print(customer.get("name"))
print(customer.get("birthday"))



numbers = {
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine",
    "0": "Zero",
}
phone = input("Phone: ")

for digit in phone:
    print(numbers.get(digit), end=" ")
else:
    print("Entered a not valid digit")


