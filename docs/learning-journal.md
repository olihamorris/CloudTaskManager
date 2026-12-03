# Learning Journal - Cloud Database (CSE 310)

## 2026-11-20 - Planning
- Reviewed the Cloud Databases requirements and the module plan template.
- Chose Python and Firestore with a task manager, and on_snapshot for the notification requirement.
- Learned that the service account key is secret and must be listed in .gitignore before the first commit.
- Created a Firebase project called cloud-database.

## 2026-11-21 - Setup
- Created a Cloud Firestore database (Standard edition, test mode) in my Firebase project.
- Learned that the Firebase console menu collapses to icons on a small screen, and that Build is now called Databases and storage.
- Downloaded the service account key and saved it as serviceAccountKey.json. I learned it is a secret and must never be uploaded.
- Used git init and a .gitignore file so the key, venv and __pycache__ are never committed. I checked it with git status.
- Created a Python virtual environment and installed firebase-admin 7.8.0 with pip.
- Challenge: a long PowerShell command did not type correctly, so I used Set-Content and Add-Content to build .gitignore one line at a time.

## 2026-11-21 (evening) - Implementation
- Created main.py and connected my Python program to Firestore using the service account key.
- Insert: db.collection("tasks").add() stored a task in the cloud.
- Retrieve: stream() read all tasks back, and I checked them in the Firebase console on my phone.
- Modify: update() changed only the done field of one task, found by its document id.
- Learned how Firestore is organised: a collection (tasks) holds documents (each task), and each document holds fields (title, done, created).

## 2026-11-22 - Implementation (delete)
- Added delete_task(), which uses document(id).delete() to remove a task permanently.
- Tested it on a temporary task so my real task was safe.
- Learned that a cloud database needs an internet connection for every action. When the network dropped, the program waited 60 seconds and failed with a 503 UNAVAILABLE error, but the code was fine.
- Learned to check my edits were saved before running: I left the add_task line on, so each run added a task and the list never got shorter.
- All four basic requirements now work: insert, retrieve, modify, delete.
- Next: real-time notifications with on_snapshot.

## 2026-11-22 - Implementation (notifications)
- Created watch.py, which uses collection("tasks").on_snapshot() to listen for changes in the cloud in real time.
- Learned that Firestore calls my function whenever data is added, modified or removed, and that the first call reports every existing task as new.
- Learned that creating files and folders does not need the virtual environment, but running Python code does, because firebase-admin is installed only inside it.
- Learned that the watcher only hears changes while it is running and connected. When my data ran out, my phone and laptop were offline, so no change was received.
- Next: repeat the notification test with internet, then add a query and a menu.

## 2026-11-22 (evening) - Publishing and video planning
- Created a public GitHub repository called CloudTaskManager with no README, .gitignore or license, so my own files can be uploaded without conflicts.
- Learned that the Code button appears only after files are uploaded, and that a public repository can be read by anyone but changed only by me.
- Planned a 4 to 5 minute video: introduction, cloud setup, code walkthrough, demo, notifications, and what I learned.
- Next: repeat the notification test with internet, upload the code to GitHub, record the video, and write the README.

## 2026-11-23 - Menu, query and publishing to GitHub
- Rebuilt main.py as a menu program with a loop, so I can add, list, mark done, delete and query tasks without editing the code.
- Query: I used where() with a FieldFilter on the done field, so Firestore returns only the unfinished tasks. The filtering happens in the cloud, not on my laptop.
- Tested every menu option with a temporary task, then deleted it so my real task stayed safe.
- Confirmed the notification requirement: watch.py printed a CHANGED line when I changed a task from my phone.
- Published to GitHub: git add, git commit, git branch -M main, git remote add origin and git push. I checked git status before committing so serviceAccountKey.json was never included.
- Challenge: git push said "repository not found". The cause was a stray full stop in the remote address. I learned that one wrong character in an address is enough to break a connection.
- Wrote README.md from the course template. I learned that the overview should describe what I wanted to learn as a developer.
- Next: record the video, upload it, add the link to the README, push the final files and submit.

## 2026-11-25 to 2026-11-27 - Video preparation and recording
- Rewrote the video script in my own simpler words and planned six parts. I record each part separately so that editing and merging are easier.
- Learned the difference in OBS Studio: Start Recording saves a video file on my laptop, while Start Streaming broadcasts live and needs a URL and a stream key.
- Learned that Window Capture shows only one window, while Display Capture shows the whole screen. Display Capture works better when I switch between the browser, the terminal and Notepad.
- Learned that the Firebase console shows a "Get started" page when the browser uses the wrong Google account. The /u/1/ address opens my second account, which owns the project.
- Recorded parts 1 and 2.

## 2026-11-28 - Video recording (OBS and part 4)
- Fixed OBS so it records my screen: Display Capture needs a display chosen, and the canvas and output resolution should match my screen (1366x768) so the video has no black borders and a smaller file size.
- Did a short test recording first to check that my terminal, my face and my voice were captured before recording the real part.
- Recorded part 4, the demo, with the menu program: I added a task, listed all tasks, marked it as done, ran the query for unfinished tasks only, deleted it, and quit. I checked in the Firebase console that the data matched at each step.
- Learned that recording each part separately makes mistakes cheap to fix, because I only redo one part.

## 2026-11-29 - Video recording and editing
- Recorded part 6 (what I learned) before part 5. Each part is its own file, so the order I record them in does not matter. I put them in order when I merge.
- Prepared part 5 (notifications). It needs internet on the laptop, so I planned a fallback: change the done field from the Firebase console on the laptop if the phone has no data.
- Spent time editing the parts I had already recorded.

## 2026-12-01 to 2026-12-03 - Troubleshooting, final recording and publishing
- Fixed the camera position in OBS using Edit Transform, and locked the source so it stays in the corner.
- Found that my listener failed to authenticate because my laptop clock was wrong (invalid_grant error). I corrected it with Windows time synchronization.
- Learned that a Firestore document's ID is not its title. I listed the documents to find the real ID.
- Tested the notifications again: [NEW] first, then [CHANGED] when I changed the done field.
- Converted my recordings to mp4 with Remux Recordings, because some formats did not play on my phone.
- Re-recorded part 6 with these lessons, merged all six parts, and uploaded the video to YouTube.
- Next: add the video link to the README, push to GitHub and submit.v# Learning Journal - Cloud Database (CSE 310)

## 2026-11-20 - Planning
- Reviewed the Cloud Databases requirements and the module plan template.
- Chose Python and Firestore with a task manager, and on_snapshot for the notification requirement.
- Learned that the service account key is secret and must be listed in .gitignore before the first commit.
- Created a Firebase project called cloud-database.

## 2026-11-21 - Setup
- Created a Cloud Firestore database (Standard edition, test mode) in my Firebase project.
- Learned that the Firebase console menu collapses to icons on a small screen, and that Build is now called Databases and storage.
- Downloaded the service account key and saved it as serviceAccountKey.json. I learned it is a secret and must never be uploaded.
- Used git init and a .gitignore file so the key, venv and __pycache__ are never committed. I checked it with git status.
- Created a Python virtual environment and installed firebase-admin 7.8.0 with pip.
- Challenge: a long PowerShell command did not type correctly, so I used Set-Content and Add-Content to build .gitignore one line at a time.

## 2026-11-21 (evening) - Implementation
- Created main.py and connected my Python program to Firestore using the service account key.
- Insert: db.collection("tasks").add() stored a task in the cloud.
- Retrieve: stream() read all tasks back, and I checked them in the Firebase console on my phone.
- Modify: update() changed only the done field of one task, found by its document id.
- Learned how Firestore is organised: a collection (tasks) holds documents (each task), and each document holds fields (title, done, created).

## 2026-11-22 - Implementation (delete)
- Added delete_task(), which uses document(id).delete() to remove a task permanently.
- Tested it on a temporary task so my real task was safe.
- Learned that a cloud database needs an internet connection for every action. When the network dropped, the program waited 60 seconds and failed with a 503 UNAVAILABLE error, but the code was fine.
- Learned to check my edits were saved before running: I left the add_task line on, so each run added a task and the list never got shorter.
- All four basic requirements now work: insert, retrieve, modify, delete.
- Next: real-time notifications with on_snapshot.

## 2026-11-22 - Implementation (notifications)
- Created watch.py, which uses collection("tasks").on_snapshot() to listen for changes in the cloud in real time.
- Learned that Firestore calls my function whenever data is added, modified or removed, and that the first call reports every existing task as new.
- Learned that creating files and folders does not need the virtual environment, but running Python code does, because firebase-admin is installed only inside it.
- Learned that the watcher only hears changes while it is running and connected. When my data ran out, my phone and laptop were offline, so no change was received.
- Next: repeat the notification test with internet, then add a query and a menu.

## 2026-11-22 (evening) - Publishing and video planning
- Created a public GitHub repository called CloudTaskManager with no README, .gitignore or license, so my own files can be uploaded without conflicts.
- Learned that the Code button appears only after files are uploaded, and that a public repository can be read by anyone but changed only by me.
- Planned a 4 to 5 minute video: introduction, cloud setup, code walkthrough, demo, notifications, and what I learned.
- Next: repeat the notification test with internet, upload the code to GitHub, record the video, and write the README.

## 2026-11-23 - Menu, query and publishing to GitHub
- Rebuilt main.py as a menu program with a loop, so I can add, list, mark done, delete and query tasks without editing the code.
- Query: I used where() with a FieldFilter on the done field, so Firestore returns only the unfinished tasks. The filtering happens in the cloud, not on my laptop.
- Tested every menu option with a temporary task, then deleted it so my real task stayed safe.
- Confirmed the notification requirement: watch.py printed a CHANGED line when I changed a task from my phone.
- Published to GitHub: git add, git commit, git branch -M main, git remote add origin and git push. I checked git status before committing so serviceAccountKey.json was never included.
- Challenge: git push said "repository not found". The cause was a stray full stop in the remote address. I learned that one wrong character in an address is enough to break a connection.
- Wrote README.md from the course template. I learned that the overview should describe what I wanted to learn as a developer.
- Next: record the video, upload it, add the link to the README, push the final files and submit.

## 2026-11-25 to 2026-11-27 - Video preparation and recording
- Rewrote the video script in my own simpler words and planned six parts. I record each part separately so that editing and merging are easier.
- Learned the difference in OBS Studio: Start Recording saves a video file on my laptop, while Start Streaming broadcasts live and needs a URL and a stream key.
- Learned that Window Capture shows only one window, while Display Capture shows the whole screen. Display Capture works better when I switch between the browser, the terminal and Notepad.
- Learned that the Firebase console shows a "Get started" page when the browser uses the wrong Google account. The /u/1/ address opens my second account, which owns the project.
- Recorded parts 1 and 2.

## 2026-11-28 - Video recording (OBS and part 4)
- Fixed OBS so it records my screen: Display Capture needs a display chosen, and the canvas and output resolution should match my screen (1366x768) so the video has no black borders and a smaller file size.
- Did a short test recording first to check that my terminal, my face and my voice were captured before recording the real part.
- Recorded part 4, the demo, with the menu program: I added a task, listed all tasks, marked it as done, ran the query for unfinished tasks only, deleted it, and quit. I checked in the Firebase console that the data matched at each step.
- Learned that recording each part separately makes mistakes cheap to fix, because I only redo one part.

## 2026-11-29 - Video recording and editing
- Recorded part 6 (what I learned) before part 5. Each part is its own file, so the order I record them in does not matter. I put them in order when I merge.
- Prepared part 5 (notifications). It needs internet on the laptop, so I planned a fallback: change the done field from the Firebase console on the laptop if the phone has no data.
- Spent time editing the parts I had already recorded.

## 2026-12-01 to 2026-12-03 - Troubleshooting, final recording and publishing
- Fixed the camera position in OBS using Edit Transform, and locked the source so it stays in the corner.
- Found that my listener failed to authenticate because my laptop clock was wrong (invalid_grant error). I corrected it with Windows time synchronization.
- Learned that a Firestore document's ID is not its title. I listed the documents to find the real ID.
- Tested the notifications again: [NEW] first, then [CHANGED] when I changed the done field.
- Converted my recordings to mp4 with Remux Recordings, because some formats did not play on my phone.
- Re-recorded part 6 with these lessons, merged all six parts, and uploaded the video to YouTube.
- Next: add the video link to the README, push to GitHub and submit.