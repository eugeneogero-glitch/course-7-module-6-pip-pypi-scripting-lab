"""Small task manager CLI using argparse and OOP."""
import argparse
import json
import os

DATA_FILE = "tasks.json"


class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def complete(self):
        self.completed = True


class User:
    def __init__(self, name, tasks=None):
        self.name = name
        self.tasks = tasks or []

    def add_task(self, title):
        self.tasks.append(Task(title))
        print(f"Task '{title}' added for {self.name}.")

    def complete_task(self, title):
        for task in self.tasks:
            if task.title == title and not task.completed:
                task.complete()
                print(f"Task '{title}' marked as complete.")
                return
        print(f"No pending task '{title}' found for {self.name}.")


def load_users():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE) as file:
        data = json.load(file)
    return {
        name: User(name, [Task(**task) for task in tasks])
        for name, tasks in data.items()
    }


def save_users(users):
    data = {name: [vars(task) for task in user.tasks] for name, user in users.items()}
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Manage user tasks.")
    commands = parser.add_subparsers(dest="command", required=True)

    for command in ("add-task", "complete-task"):
        sub = commands.add_parser(command)
        sub.add_argument("user")
        sub.add_argument("title")

    args = parser.parse_args()
    users = load_users()
    user = users.setdefault(args.user, User(args.user))

    if args.command == "add-task":
        user.add_task(args.title)
    else:
        user.complete_task(args.title)

    save_users(users)


if __name__ == "__main__":
    main()
