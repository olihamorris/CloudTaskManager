\# Learning Journal - Cloud Database (CSE 310)



\## 2026-11-20 - Planning

\- Reviewed the Cloud Databases requirements and the module plan template.

\- Chose Python and Firestore with a task manager, and on\_snapshot for the notification requirement.

\- Learned that the service account key is secret and must be listed in .gitignore before the first commit.

\- Created a Firebase project called cloud-database.



\## 2026-11-21 - Setup

\- Created a Cloud Firestore database (Standard edition, test mode) in my Firebase project.

\- Learned that the Firebase console menu collapses to icons on a small screen, and that Build is now called Databases and storage.

\- Downloaded the service account key and saved it as serviceAccountKey.json. I learned it is a secret and must never be uploaded.

\- Used git init and a .gitignore file so the key, venv and \_\_pycache\_\_ are never committed. I checked it with git status.

\- Created a Python virtual environment and installed firebase-admin 7.8.0 with pip.

\- Challenge: a long PowerShell command did not type correctly, so I used Set-Content and Add-Content to build .gitignore one line at a time.



\## 2026-11-21 (evening) - Implementation

\- Created main.py and connected my Python program to Firestore using the service account key.

\- Insert: db.collection("tasks").add() stored a task in the cloud.

\- Retrieve: stream() read all tasks back, and I checked them in the Firebase console on my phone.

\- Modify: update() changed only the done field of one task, found by its document id.

\- Learned how Firestore is organised: a collection (tasks) holds documents (each task), and each document holds fields (title, done, created).



\## 2026-11-22 - Implementation (delete)

\- Added delete\_task(), which uses document(id).delete() to remove a task permanently.

\- Tested it on a temporary task so my real task was safe.

\- Learned that a cloud database needs an internet connection for every action. When the network dropped, the program waited 60 seconds and failed with a 503 UNAVAILABLE error, but the code was fine.

\- Learned to check my edits were saved before running: I left the add\_task line on, so each run added a task and the list never got shorter.

\- All four basic requirements now work: insert, retrieve, modify, delete.

\- Next: real-time notifications with on\_snapshot.



\## 2026-11-22 - Implementation (notifications)

\- Created watch.py, which uses collection("tasks").on\_snapshot() to listen for changes in the cloud in real time.

\- Learned that Firestore calls my function whenever data is added, modified or removed, and that the first call reports every existing task as new.

\- Learned that creating files and folders does not need the virtual environment, but running Python code does, because firebase-admin is installed only inside it.

\- Learned that the watcher only hears changes while it is running and connected. When my data ran out, my phone and laptop were offline, so no change was received.

\- Next: repeat the notification test with internet, then add a query and a menu.



\## 2026-11-22 (evening) - Publishing and video planning

\- Created a public GitHub repository called CloudTaskManager with no README, .gitignore or license, so my own files can be uploaded without conflicts.

\- Learned that the Code button appears only after files are uploaded, and that a public repository can be read by anyone but changed only by me.

\- Planned a 4 to 5 minute video: introduction, cloud setup, code walkthrough, demo, notifications, and what I learned.

\- Next: repeat the notification test with internet, upload the code to GitHub, record the video, and write the README.



