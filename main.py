from abc import ABC, abstractmethod
import datetime

# ==============================
# LOGGER
# ==============================

class Logger:
    def log(self, msg):
        time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[{time}] {msg}")


logger = Logger()

# ==============================
# TASK MODEL
# ==============================

class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def complete(self):
        self.done = True

    def __str__(self):
        status = "✔" if self.done else "❌"
        return f"{self.title} [{status}]"


# ==============================
# USER SYSTEM (inheritance)
# ==============================

class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def role(self):
        pass


class Admin(User):
    def role(self):
        return "admin"


class SimpleUser(User):
    def role(self):
        return "user"


# ==============================
# TASK MANAGER
# ==============================

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)
        logger.log("Task qo‘shildi")

    def show_tasks(self):
        if not self.tasks:
            print("Task yo‘q")
            return
        for i, t in enumerate(self.tasks, 1):
            print(i, t)

    def complete_task(self, index):
        try:
            self.tasks[index].complete()
            logger.log("Task bajarildi")
        except:
            print("Xato index")

    def delete_task(self, index):
        try:
            del self.tasks[index]
            logger.log("Task o‘chirildi")
        except:
            print("Xato index")

    def save(self):
        with open("tasks.txt", "w") as f:
            for t in self.tasks:
                f.write(t.title + "|" + str(t.done) + "\n")
        logger.log("File saqlandi")

    def load(self):
        try:
            with open("tasks.txt") as f:
                for line in f:
                    title, done = line.strip().split("|")
                    t = Task(title)
                    t.done = done == "True"
                    self.tasks.append(t)
        except:
            pass


# ==============================
# MAIN
# ==============================

def main():
    manager = TaskManager()
    manager.load()

    user = Admin("Ali")
    logger.log(f"Login: {user.name} ({user.role()})")

    while True:
        print("\n1.Add 2.Show 3.Done 4.Delete 5.Save 0.Exit")
        c = input(">>> ")

        if c == "1":
            t = input("Task: ")
            manager.add_task(t)

        elif c == "2":
            manager.show_tasks()

        elif c == "3":
            i = int(input("Index: ")) - 1
            manager.complete_task(i)

        elif c == "4":
            i = int(input("Index: ")) - 1
            manager.delete_task(i)

        elif c == "5":
            manager.save()

        elif c == "0":
            manager.save()
            break


if __name__ == "__main__":
    main()
