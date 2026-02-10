📝 Note App

A simple web-based note-taking application built with Flask and MariaDB, deployed on AWS EC2.
Users can write, save, and view notes via a web interface.
............................................................................................
............................................................................................
🚀 Features

🖊️ Write and save notes

📋 View all saved notes

💾 Store notes in MariaDB

🌐 Web interface with HTML & CSS

☁️ Hosted on AWS EC2
..........................................................................................................................................................................................
🛠️ Technologies

Python + Flask

MariaDB

AWS EC2 (Linux server)

Firewall configuration & nohup for background running
..........................................................................................................................................................................................
📦 Installation

git clone https://github.com/<your-github-username>/note-app.git
cd note-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt


..........................................................................................................................................................................................
🧪 Running the App

Locally:

python3 app.py


On a server (background mode):

nohup python3 app.py &


Access in your browser:

http://<your-public-ip>:5000


Make sure port 5000 is open:

sudo firewall-cmd --permanent --add-port=5000/tcp
sudo firewall-cmd --reload

..........................................................................................................................................................................................
🔧 Database Schema

CREATE DATABASE notes_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE notes_db;

CREATE TABLE notes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  content TEXT CHARACTER SET utf8mb4,
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

..........................................................................................................................................................................................
🗂️ Project Structure

note-app/
├── app.py
├── requirements.txt
├── README.md
├── db_schema.sql
├── templates/
├── static/

..........................................................................................................................................................................................
🌐 Routes

Method	Route	Description
GET	/	View form + all notes
POST	/save	Save new note

..........................................................................................................................................................................................
🧠 How It Works

User opens the web page.

Enters a note and clicks Save.

Flask app receives the POST request.

Saves the note to MariaDB.

Redirects back to the homepage with updated notes.

..........................................................................................................................................................................................
⚠️ Common Issues

Arabic content: Use utf8mb4 in DB to prevent encoding errors.

Port already in use: Stop any running app before launching a new one.

Flask module missing: Activate virtual environment before running the app.

..........................................................................................................................................................................................
📈 Future Enhancements

User authentication

Docker deployment

Nginx + Gunicorn setup

Log user IP addresses

REST API version

..........................................................................................................................................................................................
👨‍💻 Author

Mohamed Mahmoud Hassan
DevOps Engineer