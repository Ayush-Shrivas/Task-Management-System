print("------------Welcome to my APP------------")

def task():
    tasks = []

    total_task = int(input("ENTER HOW MANY TASKS YOU WANT TO ADD = "))
    for i in range(1, total_task + 1):
        task_name = input(f"ENTER TASK {i} = ")
        tasks.append(task_name)

    print(f"Today's Tasks are:\n{tasks}")

    while True:
        operation = int(input("\nEnter:\n1 - ADD\n2 - UPDATE\n3 - DELETE\n4 - VIEW\n5 - EXIT/STOP\nYour choice = "))
        
        if operation == 1:
            add = input("ENTER TASK YOU WANT TO ADD = ")
            tasks.append(add)
            print(f"Task '{add}' has been successfully added...")

        elif operation == 2:
            updated_val = input("ENTER THE TASK NAME YOU WANT TO UPDATE = ")
            if updated_val in tasks:
                up = input("ENTER NEW TASK = ")
                ind = tasks.index(updated_val)
                tasks[ind] = up
                print(f"UPDATED TASK: '{updated_val}' → '{up}'")
            else:
                print("Task not found!")

        elif operation == 3:
            del_val = input("WHICH TASK YOU WANT TO DELETE = ")
            if del_val in tasks:
                tasks.remove(del_val)
                print(f"TASK '{del_val}' HAS BEEN DELETED...")
            else:
                print("Task not found!")

        elif operation == 4:
            print(f"TOTAL TASKS = {tasks}")

        elif operation == 5:
            print("CLOSING THE PROGRAM...")
            break

        else:
            print("INVALID INPUT")

# Run the program
task()
