class TaskManager():
    def __init__(self):
        self.tasks = []
    def add_task(self,name,priority):
        if priority not in ("low", "medium", "high"):
            print("please enter a proper priority")
            return
        else:
            task = {"name": name, "priority": priority, "done": False}
            self.tasks.append(task)
            print("added!")
            return
    def remove_task(self,name):
        for task in self.tasks:
            if task["name"] == name:
                self.tasks.remove(task)
                print("deleted!")
                return
        print("the task doesn't exist")
    def search_tasks(self,name):
        for task in self.tasks:
            if task["name"] == name:
                print(f"{task["name"]} : {task["priority"]}")
                return
        print("the task doesn't exist for search")
    def complete_task(self,name):
        for task in self.tasks:
            if task["name"] == name:
                task["done"] = True
                print("the task has done.")
                return
        print("the task doesn't exist")
    def show_tasks(self):
        for task in self.tasks:
            print(f"{task["name"]} ::: {task["priority"]}")
            if task["done"] == False:
                print(f"{task["done"]} ::: not done")
            else:
                print(f"{task["done"]} ::: done")
    def show_by_priority(self,priority):
        for task in self.tasks:
            if task["priority"] == priority:
                print(f"{task["name"]} : {task["priority"]}")
                return
        print("the task doesn't exist for search")
