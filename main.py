import random
import string
import pyperclip


# ask user for number of digits for password
print("=== Password Generator ===")

user_input = int(input("Enter password length (minimum 8, maximum 25): "))
if user_input < 8:
    print("needs to be greater then 8")
elif user_input > 25:
    print("needs to be less then 25")
else:
    user_input_lower = input("Include lowercase letters? (y/n): ").lower()
    user_input_upper = input("Include uppercase letters? (y/n): ").lower()
    user_input_numbers = input("Include digits? (y/n): ").lower()
    user_input_special = input("Include special characters? (y/n): ").lower()

    # we got the alpha and digits and special chars set ups
    lower_alpha = string.ascii_lowercase
    upper_alpha = string.ascii_uppercase
    digit_alpha = string.digits
    special_digits = "!@#$%^&*-=_+"


    # NEED TO COMBINE THEN GENERATE FIRST

    pool_results = ""

    if user_input_lower == "y":
        pool_results += lower_alpha

    if user_input_upper == "y":
        pool_results += upper_alpha

    if user_input_numbers == "y":
        pool_results += digit_alpha

    if user_input_special == "y":
        pool_results += special_digits

    if not pool_results:
        print("You must select at least one character type.")
    else:
        results = "".join(random.choice(pool_results) for _ in range(user_input) )

        print(f"\nGenerated Password: {results}")

# strength meter
        score = 0

        if any(char.islower() for char in results):
            score += 1

        if any(char.isupper() for char in results):
            score += 1

        if any(char.isdigit() for char in results):
            score += 1

        if any(not char.isalnum() for char in results):
            score += 1

        if user_input >= 12:
            score += 1

        if user_input >= 16:
            score += 3

        if score <= 2:
            strength = "weak"

        elif score <= 4:
            strength = "medium"

        else:
            strength = "strong"

        print(f"\nThe Strength of your password is {strength}")

        # the input count

        input_counter = 0

        if user_input_lower == "y":
            input_counter += 1

        if user_input_upper == "y":
            input_counter += 1

        if user_input_numbers == "y":
            input_counter += 1

        if user_input_special == "y":
            input_counter += 1

        print(f"Variety Score: {input_counter}/4")

        # clip board section
        user_clip = input("Copy to Clipboard (y or n): ")
        if user_clip == 'y':
            clip_pass = pyperclip.copy(results)
            print("Copied to clipboard!")

