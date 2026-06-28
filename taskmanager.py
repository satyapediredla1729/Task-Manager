class Task:   
    def __init__(self,title,status):
        self.title = title
        self.status = status   
    def show_details(self):
        print("title:",self.title)
        print("status:",self.status)
    def complete_task(self):
        self.status = "completed"

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self,task):
        self.tasks.append(task)
        print(self.tasks)

    def show_tasks(self):
        for task in self.tasks:
            task.show_details()

    def search_task(self,title):      
        for task in self.tasks:
            if task.title == title:
                task.show_details()

    def completed_task(self):
        for task in self.tasks:
            if task.status == "completed":
                task.show_details()  
       
    def delete_task(self,title):
        for task in self.tasks:
            if task.title == title:
                self.tasks.remove(task)

    def mark_task_as_complete(self,title):
        for task in self.tasks:
            if task.title == title:
                task.status = "completed"
task1 = Task("learning python","pending")
task2 = Task("learn dsa","completed")
task3 = Task("build ai agent","pending")
manager = TaskManager()
while True:
        print("1.add task")
        print("2.show task")
        print("3.search task")
        print("4.completed task")
        print("5.delete task")
        print("6.mark task as completed")
        print("7.exit")
        choice = input("enter(1-7)")

        if choice == "1":
            title = input("enter the task:")
            new_task = Task(title,"pending")
            manager.add_task(new_task)
        elif choice == "2":
            manager.show_tasks()
        elif choice == "3":
            title = input("enter the title:")
            manager.search_task(title)
        elif choice == "4":
            manager.completed_task()
        elif choice == "5":
            title = input("enter the title:")
            manager.delete_task(title)
        elif choice == "6":
            title = input("enter the title:")
            manager.mark_task_as_complete(title)
            
        elif choice == "7":
            exit()
        else:
            print("enter a valid item to open")



       

