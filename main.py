a = input("Please enter an alphabet: ")
if (65<= ord(a) <= 90) or (97<= ord(a) <= 122):
    print(f"{ord(a)} is the ascii value of {a}")
else:
    print(f"{a} is not an alphabet")