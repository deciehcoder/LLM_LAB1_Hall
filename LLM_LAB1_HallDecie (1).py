''' 
Decie Hall
11/9/2026
LLM_LAB1
User's create a task list to help manage their day
'''

# Create seperate lists for each user.
usernames = []
all_tasks=[]

# Display user's tasks
def view_tasks(tasks):

    print("-------Your Tasks-------")

    if len(tasks) == 0:
        print("You do not have any tasks yet.")
    else:
        for number in range(len(tasks)):
            print(str(number + 1) + ". " + tasks[number])


# Function to add a task
def add_task(tasks):

    new_task = input("Enter a task: ")

    if new_task == "":
        print("You must enter a task.")

    else:
        tasks.append(new_task)
        print("Task added successfully!")


# Function to delete a task
def delete_task(tasks):

    view_tasks(tasks)

    if len(tasks) > 0:

        choice = int(input("Enter the task number to delete: "))

        if choice >= 1 and choice <= len(tasks):

            removed_task = tasks.pop(choice - 1)

            print(removed_task + " was deleted.")

        else:
            print("That task number does not exist.")


# Main program
print("================================")
print("       TO-DO MANAGER            ")
print("================================")

while True:

    print("1. Create or Open Profile")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        username = input("Enter your username: ")

        # Check whether the username already exists.
        if username in usernames:

            user_number = usernames.index(username)

            print("Welcome back, " + username + "!")

        else:

            usernames.append(username)

            all_tasks.append([])

            user_number = len(usernames) - 1

            print("Welcome, " + username + "!")
            print("Your new task list has been created.")

        # Open the user's personal task list.
        current_tasks = all_tasks[user_number]

        while True:

            print("----- " + username + "'S MENU -----")

            print("1. Add a Task")
            print("2. View Tasks")
            print("3. Delete a Task")
            print("4. Log Out")

            menu_choice = input("Choose an option: ")

            if menu_choice == "1":

                add_task(current_tasks)

            elif menu_choice == "2":

                view_tasks(current_tasks)

            elif menu_choice == "3":

                delete_task(current_tasks)

            elif menu_choice == "4":

                print("You have been logged out.")

                break

            else:

                print("Invalid choice. Try again.")

    elif choice == "2":

        print("Thank you for using the To-Do Manager!")

        break

    else:

        print("Invalid choice. Please try again.")

