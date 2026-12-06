score = int(input("Enter your score: "))

'''
if score >= 90:
    print("You got an A!")
elif score >= 80:
    print("You got a B!")
elif score >= 70:
    print("You got a C!")
else:
    print("You got a D or F.")
'''

age = int(input("Enter your age: "))
pro = input("Are you a professional? (yes/no): ")

if age >= 18:
    if pro == "yes":
        print("You are eligible to participate in the professional category.")
    else:
        print("You are eligible to participate in the amateur category.")
else:
    print("You are not eligible to participate.")

status = "Adult" if age >= 18 else "Minor"
print("You are classified as:", status)
