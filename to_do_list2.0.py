class Todo:
    def __init__(self, task):
        self.task = task
        self.completed = False

    def mark_as_done(self):
        self.completed = True

    def __str__(self):
        status = "✅ Done" if self.completed else "❌ Pending"
        return f"{self.task} [{status}]"

class TodoList:
    def __init__(self):
        self.todos = []

    def enumerate(self):
        for index, todo in enumerate(self.todos):
            print(f"{index + 1}. {todo}")

    def add(self, task):
        self.todos.append(Todo(task))
        print(f"Your todo list includes:")
        for index, todo in enumerate(self.todos):
            print(f"{index + 1}. {todo}")

    def remove(self):
        try:
            print("Below is your available todo")
            self.enumerate()
            edit = int(input("Enter todo number to remove: "))
            self.todos.pop(edit - 1)
            print(f"Your todo after edit is:")
            self.enumerate()
        except (IndexError, ValueError):
            print("That number does not exist in your todo list.")

    def complete(self):
        self.show()
        try:
            done = int(input("Enter the completed todo: ")) - 1
            self.todos[done].mark_as_done()
            print(f"Your remaining todo is:")
            self.enumerate()
        except (IndexError, ValueError):
            print("That number does not exist in your todo list.")

    def show(self):
        print("This is what you have in your todo list:")
        self.enumerate()


print("Welcome to your to-do list app.")
to_do_list = TodoList()

while True:
    print("What would you like to do:")
    options = ["Add", "Remove", "Complete", "show", "quit"]
    for index, option in enumerate(options):
        print(f"{index + 1}. {option}")
    to_do = input("Enter here: ")

    if to_do == "1":
        todo = input("Enter todo: ")
        to_do_list.add(todo)
    elif to_do == "2":
        to_do_list.remove()
    elif to_do == "3":
        to_do_list.complete()
    elif to_do == "4":
        to_do_list.show()
    elif to_do == "5":
        print("That is all for now.")
        break
    else:
        print("Please enter a valid option")