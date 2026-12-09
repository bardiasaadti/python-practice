from mytask.tasks import TaskManager

if __name__ == "__main__":
    tsk = TaskManager()
    while True:
        print("""
        1.add task
        -------------
        2.remove task
        --------------
        3.search task
        --------------
        4.show tasks
        --------------
        5.show complete tasks
        --------------
        6.show priority
        --------------
        7.exit""")
        choice = input("enter your choice: ")
        if choice not in ("1", "2", "3", "4", "5", "6", "7"):
            print("please enter a valid number")
            continue
        if choice == "1":
            task_name = input("enter task: ")
            task_priority = input("enter priority: ")
            tsk.add_task(task_name,task_priority)
        elif choice == "2":
            remove_task = input("enter task: ")
            tsk.remove_task(remove_task)
        elif choice == "3":
            search_task = input("enter task: ")
            tsk.search_tasks(search_task)
        elif choice == "4":
            tsk.show_tasks()
        elif choice == "5":
            completed_task = input("enter task: ")
            tsk.complete_task(completed_task)
        elif choice == "6":
            priority_tasks = input("enter priority: ")
            tsk.show_by_priority(priority_tasks)
        elif choice == "7":
            break


