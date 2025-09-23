def add_tasks(task):
    tasks.append(task)
    return "added the task"

def view_tasks():
    if len(tasks) == 0:
        return "No tasks to be displayed"
    else:
        result = ""
        if len(tasks) > 0:
            for task in tasks:
                result += f"- {task}\n"
            return result.strip()



tasks= []
print("Enter your tasks (type 'done' to finish):")
try:
    while True:
        user_input = input("Enter the task: ")
        if (user_input.lower() == 'done'):
            break
        if not user_input.strip():
            print("Task cannot be empty.")
            continue
        print(add_tasks(user_input))
except KeyboardInterrupt:
    print("\nInput interrupted by user. Exiting...")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

print("\nYour tasks:")
print(view_tasks())