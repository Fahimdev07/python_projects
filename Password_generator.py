try:
    import random
    import string

    password = []

    Length = int(input("Enter the length of the password :"))

    if Length < 8:
        print("The minimum length of the password must be 8")

    else:
        small_case = string.ascii_lowercase
        upper_case = string.ascii_uppercase
        special = string.punctuation
        digits = string.digits

        passw = random.choice(small_case)
        password.append(passw)

        passw = random.choice(upper_case)
        password.append(passw)

        passw = random.choice(special)
        password.append(passw)

        passw = random.choice(digits)
        password.append(passw)

        for i in range(Length - 4) :
            characters= digits + special + upper_case +small_case 
            passw = random.choice(characters)
            password.append(passw)
    random.shuffle(password)
    password ="".join(password)
    print("Your generated password is :",password)

except ValueError:
    print("Enter the number in digits")