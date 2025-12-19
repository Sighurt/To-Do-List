tasks = []

def display_tasks ():
    print("")
    task = input("\033[90mEnter a task: \033[0m")
    tasks.append(task)
    print(f"\033[90m{tasks} is now your list! \033[0m")

display_tasks()
display_tasks()
display_tasks()
display_tasks()
display_tasks()

print("\nAlright, alright! Stop being an overachiever! Here is your complete list:")
print("")

for i, task in enumerate(tasks, start=1):
    print(f"\033[91m{i}. {task} \033[0m")

def machine ():
    task_number = int(input("\nWhat did you achieve?: "))
    if 1 <= task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)
        print(f"\nRemoved: {removed_task}")
        print("")
    else:
        print("\nThat list item doesn't exist! ")

    for i, task in enumerate(tasks, start=1):
        print(f"\033[91m{i}. {task} \033[0m")

machine()
machine()
machine()
machine()
machine()

input("Wow, you completed your list, you are super cool!")



