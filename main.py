"""
Cloud Database - CSE 310 Cloud Databases module
main.py: a menu-driven task manager that stores tasks in Google Firestore.
Features: add (insert), list (retrieve), mark done (modify),
delete, and show only unfinished tasks (query).
"""

import firebase_admin
from firebase_admin import credentials, firestore
from google.cloud.firestore_v1.base_query import FieldFilter

# Load the secret service account key (this file is NOT uploaded to GitHub)
cred = credentials.Certificate("serviceAccountKey.json")

# Connect this program to the Firebase project
firebase_admin.initialize_app(cred)

# Create the Firestore client used for all database work
db = firestore.client()


def add_task(title):
    """Insert a new task into the 'tasks' collection."""
    db.collection("tasks").add({
        "title": title,
        "done": False,
        "created": firestore.SERVER_TIMESTAMP,
    })
    print(f"Added task: {title}")


def show_tasks(docs):
    """Print tasks with numbers and return their document ids."""
    ids = []
    for number, doc in enumerate(docs, start=1):
        task = doc.to_dict()
        status = "done" if task["done"] else "not done"
        print(f"{number}. {task['title']} ({status})")
        ids.append(doc.id)  # keep each id so we can modify or delete later
    if not ids:
        print("No tasks found.")
    return ids


def list_tasks():
    """Retrieve every task from the cloud and show it."""
    print("All tasks:")
    return show_tasks(db.collection("tasks").stream())


def list_unfinished():
    """Query: ask Firestore for only the tasks where done is False."""
    print("Unfinished tasks:")
    query = db.collection("tasks").where(
        filter=FieldFilter("done", "==", False)
    )
    return show_tasks(query.stream())


def mark_done(task_id):
    """Modify a task: change only its 'done' field to True."""
    db.collection("tasks").document(task_id).update({"done": True})
    print("Task marked as done.")


def delete_task(task_id):
    """Delete a task permanently from the 'tasks' collection."""
    db.collection("tasks").document(task_id).delete()
    print("Task deleted.")


def choose_task(ids, action):
    """Ask for a task number and return the matching id, or None."""
    if not ids:
        return None
    choice = input(f"Type the number of the task to {action}: ")
    if choice.isdigit() and 1 <= int(choice) <= len(ids):
        return ids[int(choice) - 1]
    print("That number is not in the list.")
    return None


def main():
    """Show the menu again and again until the user chooses to quit."""
    while True:
        print("\n--- Cloud Task Manager ---")
        print("1. Add a task")
        print("2. Show all tasks")
        print("3. Mark a task as done")
        print("4. Delete a task")
        print("5. Show only unfinished tasks")
        print("0. Quit")
        option = input("Choose an option: ").strip()

        if option == "1":
            title = input("Task title: ").strip()
            if title:
                add_task(title)
            else:
                print("A task needs a title.")
        elif option == "2":
            list_tasks()
        elif option == "3":
            task_id = choose_task(list_tasks(), "mark as done")
            if task_id:
                mark_done(task_id)
        elif option == "4":
            task_id = choose_task(list_tasks(), "DELETE")
            if task_id:
                delete_task(task_id)
        elif option == "5":
            list_unfinished()
        elif option == "0":
            print("Goodbye.")
            break
        else:
            print("Please choose a number from the menu.")


main()