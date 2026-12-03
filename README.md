\# Overview

I am a software developer in training, and I wrote Cloud Task Manager to learn how a program can store and share its data in the cloud instead of only on one computer. The program is a menu-driven task manager written in Python. It connects to a Google Firestore cloud database, so every task is saved online and can be seen from any device.

To use it, run `python main.py` and choose from the menu: add a task, show all tasks, mark a task as done, delete a task, or show only the unfinished tasks. A second program, `watch.py`, listens to the database and prints a message the moment a task is added, changed or deleted, even when the change is made from another device such as a phone.

My purpose was to learn how to insert, read, modify, delete and query data in a cloud database, and how to receive real-time notifications. These are skills I need for the educational applications I plan to build.

\[Software Demo Video](http://youtube.link.goes.here)

\# Cloud Database

I used Google Firestore, part of Google Firebase. It is a NoSQL cloud database that stores data as documents inside collections. The data lives on Google's servers, and my Python program reaches it through the firebase-admin library using a private service account key.

The database has one collection called `tasks`. Each document in it is one task, and has three fields:

\- `title` (string): the name of the task

\- `done` (boolean): false when the task is unfinished, true when it is finished

\- `created` (timestamp): the time the task was added, set by the server

\# Development Environment

I wrote and tested the software on a Windows laptop using Notepad and PowerShell, with Git for version control and GitHub to publish the code. I created and managed the database in the Firebase console.

The programming language is Python 3.11. The only library I installed is firebase-admin (version 7.8.0), which includes the Firestore client. The service account key file, `serviceAccountKey.json`, is secret, so it is listed in `.gitignore` and is not in this repository. To run the program, you need to create your own Firebase project and key, and save the key file in the project folder with that name.

\# Useful Websites



\- \[Firebase Admin SDK setup](https://firebase.google.com/docs/admin/setup)

\- \[Cloud Firestore documentation](https://firebase.google.com/docs/firestore)

\- \[Get realtime updates with Cloud Firestore](https://firebase.google.com/docs/firestore/query-data/listen)

\- \[Git documentation](https://git-scm.com/doc)

\# Future Work

\- Let the user edit the title of an existing task

\- Add due dates and sort tasks by date

\- Add user authentication so each person sees only their own tasks

\- Handle network errors with a friendly message instead of a long error

\- Build a mobile or web screen for the same database

