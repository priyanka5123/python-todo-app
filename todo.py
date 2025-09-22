def add_tasks(task):
    tasks.append(task)
    return "added the task"

def view_tasks():
    if len(tasks) == 0:
        return "No tasks to be displayed"
    else:
        if len(tasks) > 0:
            for task in tasks:
                # print(task)
                return task



tasks= []
input = input("Enter the task: ")
print(add_tasks(input))

print(view_tasks())