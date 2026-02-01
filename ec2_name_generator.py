import random
import string

def ec2_random_name_generator():
    allowed_departments = ["marketing", "accounting", "finops"]

    dept_input = input("Enter your department (Marketing, Accounting, FinOps): ").strip().lower()

    if dept_input not in allowed_departments:
        print("Sorry — only Marketing, Accounting, and FinOps should use this Name Generator.")
        return

    count_str = input("How many EC2 instance names do you need? ").strip()

    if not count_str.isdigit():
        print("Please enter a whole number (example: 3).")
        return

    count = int(count_str)
    if count <= 0:
        print("Please enter a number greater than 0.")
        return

    names = set()

    while len(names) < count:
        letters = ''.join(random.choices(string.ascii_lowercase, k=3))
        numbers = ''.join(random.choices(string.digits, k=3))
        unique_name = f"{dept_input}-ec2-{letters}{numbers}"
        names.add(unique_name)

    print("\nGenerated EC2 Names:")
    for name in names:
        print(name)

ec2_random_name_generator()
