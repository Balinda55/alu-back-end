#!/usr/bin/python3
"""Exports all employees' TODO lists to todo_all_employees.json."""
import json
import requests

if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com/"
    users = requests.get(url + "users").json()

    all_tasks = {}
    for user in users:
        user_id = user.get("id")
        todos = requests.get(url + "todos",
                             params={"userId": user_id}).json()
        all_tasks[str(user_id)] = [{"username": user.get("username"),
                                    "task": task.get("title"),
                                    "completed": task.get("completed")}
                                   for task in todos]

    with open("todo_all_employees.json", "w") as json_file:
        json.dump(all_tasks, json_file)
