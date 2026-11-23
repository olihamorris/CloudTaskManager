"""
Cloud Database - CSE 310 Cloud Databases module
watch.py: listen for changes in the 'tasks' collection in real time
using Firestore's on_snapshot.
"""

import firebase_admin
from firebase_admin import credentials, firestore

# Load the secret service account key (this file is NOT uploaded to GitHub)
cred = credentials.Certificate("serviceAccountKey.json")

# Connect this program to the Firebase project
firebase_admin.initialize_app(cred)

# Create the Firestore client used for all database work
db = firestore.client()


def on_tasks_change(col_snapshot, changes, read_time):
    """Called by Firestore every time the 'tasks' collection changes."""
    for change in changes:
        task = change.document.to_dict()
        title = task.get("title", "(no title)")

        if change.type.name == "ADDED":
            print(f"[NEW] {title}")
        elif change.type.name == "MODIFIED":
            status = "done" if task.get("done") else "not done"
            print(f"[CHANGED] {title} is now {status}")
        elif change.type.name == "REMOVED":
            print(f"[DELETED] {title}")


# Start listening. Firestore will call on_tasks_change when data changes.
watch = db.collection("tasks").on_snapshot(on_tasks_change)

print("Listening for changes in the cloud. Press Enter to stop.")
input()

# Stop listening cleanly
watch.unsubscribe()
print("Stopped listening.")