   
'''
Course: Introduction to Programming Fundamentals ( CS 1101-01)
Student:  Udyan Bala
Student ID:  C110526688
Email:  udyan102bala@gmail.com
    



                                                                      Assignment : Unit 2
Q1. Conditional statements
Part a :
Purpose of each statement:  Conditional statements let a program choose between actions depending on whether a condition is true or false (Mohbey & Acharya, 2023).
if tests a condition. Its indented block runs only when the condition is True.
elif ("else if") adds further conditions. It is checked only if every earlier condition was False, and a program may have many elif branches.
else has no condition. It is the fallback block that runs when none of the earlier conditions were true.
How Python decides which block to run: 
   Python evaluates the conditions from top to bottom. It runs the block of the first condition that is True and skips all remaining elif and else branches (Chandrakar & Bahadure, 2023). Indentation marks which statements belong to each block. For example, if a user enters age 25, age < 18 is False, so Python moves on. age <= 40 is True, so it prints "Regular Fitness Program" and ignores the else. Because only one branch can run, the order of conditions matters.
Part b :'''


#####            Question 1: Code  ########


print("Hello, Welcome to SmartFit!\n")

# Repeat until a valid age is entered
while True:
    try:
      age = float(input("Please enter your age so we can suggest a suitable program: "))
    except ValueError:
        print("Invalid input. Please enter your age as a number.\n")
        continue
    if age <= 0 or age > 120:
        print("Invalid age. Please enter an age between 1 and 120.\n")
        continue
    break

if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")




'''
                                  Q2. Logical operators
Part a
Logical operators combine Boolean expressions into one decision (Mohbey & Acharya, 2023).
and is True only when both sides are True.
or is True when at least one side is True.
not reverses a Boolean value.
Python evaluates not first, then and, then or, and parentheses can override this order. In the SmartFit program, age >= 40 and has_condition identifies users who need medical clearance. The expression age < 40 or not has_condition identifies users who may proceed. The answer "yes" or "no" is converted to True or False so it can be used in these expressions. Any other answer prints an error message, and the program asks again until the input is valid.
Adds the medical-condition check (Q1 code stays the same)'''

######### Question 2 : Code
print("Hello, Welcome to SmartFit!\n")

# Repeat until a valid age is entered
while True:
    try:
      age = float(input("Please enter your age so we can suggest a suitable program: "))
    except ValueError:
        print("Invalid input. Please enter your age as a number.\n")
        continue
    if age <= 0 or age > 120:
        print("Invalid age. Please enter an age between 1 and 120.\n")
        continue
    break

if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")


# Repeat until the answer is exactly yes or no
while True:
    answer = input("\nDo you have any medical conditions? (yes/no): ").strip().lower()
    if answer == "yes":
        has_condition = True
        break
    elif answer == "no":
        has_condition = False
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

if age >= 40 and has_condition:
    print("Medical clearance required before joining.")
elif age < 40 or not has_condition:
    print("You can proceed with registration.")

  
   


'''
    Q3. Nested conditionals and nested logical operators
    A nested conditional is an if statement placed inside another if, elif, or else block. The inner condition is evaluated only when the outer condition is true (Chandrakar & Bahadure, 2023). In the SmartFit program, the question about personal training is asked only after the user selects Basic, so it is nested inside the Basic branch. The Premium branch needs no extra question and prints its price directly.
          Logical operators then refine the offers. A user who is Premium and under 30 receives the youth discount. A user who is Basic and declined training is advised to upgrade. A user who is Premium and has a medical condition is recommended for a free consultation. Each rule joins two facts with and, so it fires only when both are true.
Program design
    Each input sits inside a while True loop. Valid input ends the loop with break, and invalid input prints a message and repeats only that question. A try/except block also handles non-numeric ages, such as letters, which would otherwise crash the program. The .strip().lower() calls make the program accept "Yes", " YES ", and "basic" alike.
               Part 1: Membership with nested conditionals'''


#############   Question 3: part 1: Code
print("Hello, Welcome to SmartFit!\n")

# ---------- Q1: Age and program eligibility ----------
while True:
    try:
        age = float(input("Please enter your age so we can suggest a suitable program: "))
    except ValueError:
        print("Invalid input. Please enter your age as a number.\n")
        continue
    if age <= 0 or age > 120:
        print("Invalid age. Please enter an age between 1 and 120.\n")
        continue
    break

if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")

# ---------- Q2: Medical condition and logical operators ----------
while True:
    answer = input("\nDo you have any medical conditions? (yes/no): ").strip().lower()
    if answer == "yes":
        has_condition = True
        break
    elif answer == "no":
        has_condition = False
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

if age >= 40 and has_condition:
    print("Medical clearance required before joining.")
elif age < 40 or not has_condition:
    print("You can proceed with registration.")

# ---------- Q3 Part 1: Membership with nested conditionals ----------
while True:
    membership = input("\nSmartFit offers two memberships: Basic and Premium.\n"
                       "Which type would you like? ").strip().lower()
    if membership == "basic" or membership == "premium":
        break
    print("Invalid input. Please enter 'Basic' or 'Premium'.")

if membership == "basic":
    # Nested: this question is asked only if the user chose Basic
    while True:
        training = input("Would you like personal training? (yes/no): ").strip().lower()
        if training == "yes" or training == "no":
            break
        print("Invalid input. Please enter 'yes' or 'no'.")

    if training == "yes":
        print("Basic plan with personal training: $45 per month.")
    else:
        print("Basic plan: $30 per month.")
else:
    print("Premium plan: $60 per month.")
 

'''
Part 2 : Implementation with Nested Conditionals and Nested Logical Operators
'''
Question 3: Part 2: Code
print("Hello, Welcome to SmartFit!\n")

# ---------- Q1: Age and program eligibility ----------
while True:
    try:
        age = float(input("Please enter your age so we can suggest a suitable program: "))
    except ValueError:
        print("Invalid input. Please enter your age as a number.\n")
        continue
    if age <= 0 or age > 120:
        print("Invalid age. Please enter an age between 1 and 120.\n")
        continue
    break

if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")
else:
    print("You are eligible for the Senior Wellness Program.")

# ---------- Q2: Medical condition and logical operators ----------
while True:
    answer = input("\nDo you have any medical conditions? (yes/no): ").strip().lower()
    if answer == "yes":
        has_condition = True
        break
    elif answer == "no":
        has_condition = False
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

if age >= 40 and has_condition:
    print("Medical clearance required before joining.")
elif age < 40 or not has_condition:
    print("You can proceed with registration.")

# ---------- Q3: Membership, nested conditionals and special offers ----------
while True:
    membership = input("\nSmartFit offers two memberships: Basic and Premium.\n"
                       "Which type would you like? ").strip().lower()
    if membership == "basic" or membership == "premium":
        break
    print("Invalid input. Please enter 'Basic' or 'Premium'.")

if membership == "basic":
    while True:
        training = input("Would you like personal training? (yes/no): ").strip().lower()
        if training == "yes" or training == "no":
            break
        print("Invalid input. Please enter 'yes' or 'no'.")

    if training == "yes":
        print("Basic plan with personal training: $45 per month.")
    else:
        print("Basic plan: $30 per month.")
        # Offer: Basic membership AND no personal training
        print("Consider upgrading to Premium for more benefits!")

else:
    print("Premium plan: $60 per month.")

    # Offer: Premium membership AND age under 30
    if age < 30:
        print("You qualify for a youth discount! 10% off your plan.")

    # Offer: Premium membership AND a medical condition
    if has_condition:
        print("We recommend a free consultation before starting.")






'''
References
I. Chandrakar, S., & Bahadure, N. B. (2023). Python for everyone: Learn and polish your coding skills in Python (English ed.). BPB Publications. 
II. Mohbey, K. K., & Acharya, M. (2023). Basics of Python programming: A quick guide for beginners. Bentham Science Publishers. 
'''




