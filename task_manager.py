# ===== Importing external modules ===========
from datetime import datetime

# ==== Login Section ====
# Load all usernames and passwords into a dictionary for easy validation
users = {}
with open("user.txt", "r") as user_file:
    for line in user_file:
        username, password = line.strip().split(", ")
        users[username] = password

# User login validation
print("=== LOGIN ===")
while True:
    username_input = input("Enter your username: ").strip()
    password_input = input("Enter your password: ").strip()

    if username_input in users and users[username_input] == password_input:
        print(f"\nWelcome, {username_input}! You have successfully logged in.\n")
        break
    else:
        print("Invalid username or password. Please try again.\n")

# ===== Menu Section =====
while True:
    menu = input(
        '''Select one of the following options:
r  - register a user
a  - add task
va - view all tasks
vm - view my tasks
e  - exit
: '''
    ).lower()

    # ===== Register User =====
    if menu == 'r':
        if username_input != "admin":
            print("Only the admin user can register new users.\n")
            continue

        new_username = input("Enter a new username: ").strip()
        if new_username in users:
            print("This username already exists. Please choose another.\n")
            continue

        new_password = input("Enter a new password: ").strip()
        confirm_password = input("Confirm the password: ").strip()

        if new_password == confirm_password:
            with open("user.txt", "a") as user_file:
                user_file.write(f"\n{new_username}, {new_password}")
            users[new_username] = new_password
            print(f"User '{new_username}' has been successfully registered.\n")
        else:
            print("Passwords do not match. Please try again.\n")

    # ===== Add Task =====
    elif menu == 'a':
        assigned_user = input("Enter the username of the person the task is assigned to: ").strip()

        if assigned_user not in users:
            print("That user does not exist. Please register them first.\n")
            continue

        task_title = input("Enter the title of the task: ").strip()
        task_description = input("Enter a description of the task: ").strip()
        due_date = input("Enter the due date of the task (e.g., 20 Oct 2025): ").strip()

        # Current date and default completion status
        assigned_date = datetime.now().strftime("%d %b %Y")
        task_complete = "No"

        # Write to file
        with open("tasks.txt", "a") as task_file:
            task_file.write(f"\n{assigned_user}, {task_title}, {task_description}, {assigned_date}, {due_date}, {task_complete}")

        print("\nTask successfully added!\n")

    # ===== View All Tasks =====
    elif menu == 'va':
        print("\n=== ALL TASKS ===\n")
        with open("tasks.txt", "r") as task_file:
            for line in task_file:
                username, title, description, assigned_date, due_date, completed = line.strip().split(", ")
                print(f"Task:          {title}")
                print(f"Assigned to:   {username}")
                print(f"Date assigned: {assigned_date}")
                print(f"Due date:      {due_date}")
                print(f"Task complete: {completed}")
                print(f"Description:   {description}")
                print("-" * 50)
        print()

    # ===== View My Tasks =====
    elif menu == 'vm':
        print(f"\n=== TASKS FOR {username_input.upper()} ===\n")
        found_task = False

        with open("tasks.txt", "r") as task_file:
            for line in task_file:
                username, title, description, assigned_date, due_date, completed = line.strip().split(", ")

                if username == username_input:
                    found_task = True
                    print(f"Task:          {title}")
                    print(f"Assigned to:   {username}")
                    print(f"Date assigned: {assigned_date}")
                    print(f"Due date:      {due_date}")
                    print(f"Task complete: {completed}")
                    print(f"Description:   {description}")
                    print("-" * 50)

        if not found_task:
            print("You have no tasks assigned.\n")
        print()

    # ===== Exit Program =====
    elif menu == 'e':
        print("Goodbye!!!")
        break

    else:
        print("You have entered an invalid input. Please try again.\n")
