def add_tasks(task):
    tasks.append(task)
    return f"{task} added."

def view_tasks():
    if len(tasks) == 0:
        return "No tasks to be displayed"
    else:
        result = ""
        if len(tasks) > 0:
            for idx,task in enumerate(tasks, start=1):
                result += f"{idx}. {task}\n"
            return result.strip()

def delete_task(index):
    try:
        deleted = tasks.pop(index-1)
        return f"Deleted task: '{deleted}'"
    except IndexError:
        return "Invalid task number."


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

print("\ndelete task:")
try:
    task_number = int(input("Enter task number to delete: "))
    print(delete_task(task_number))
except ValueError:
    print("Enter a valid number.")