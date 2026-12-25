```markdown
# 💻 Simple Social Media Application

<p align="center">
  <b>A Simple Offline Social Media Application Built with Python and SQLite</b>
  <br><br>
  A beginner-friendly project demonstrating user authentication, database management, and social media post functionality.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Offline-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

## 📖 About The Project

The **Simple Social Media Application** is a Python-based offline project developed to demonstrate the core functionalities of a basic social networking platform.

It allows users to register with automatically generated credentials, authenticate their accounts, create posts, and retrieve previously published posts using a local SQLite database.

This project focuses on strengthening fundamental programming skills, database connectivity, and backend development concepts.

## ✨ Key Features

| Feature | Description |
|---|---|
| 👤 User Registration | Automatically generates user credentials. |
| 🔐 User Login | Authenticates registered users. |
| 🆔 Unique User ID | Generates user IDs using SQLite `AUTOINCREMENT`. |
| 🔒 Password Hashing | Uses SHA-256 for password hashing. |
| 📝 Create Posts | Allows users to publish text-based posts. |
| 📚 View Posts | Retrieves and displays saved posts. |
| 🗄️ Database Management | Stores user information and posts locally. |
| ⚠️ Error Handling | Handles basic database errors. |

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Database:** SQLite3
- **Password Hashing:** `hashlib`
- **Query Language:** SQL
- **Code Editor:** Visual Studio Code

## 📁 Project Structure

```text
Simple-social-media-application/
│
├── database.py
│   └── Database and table creation
│
├── auth.py
│   └── User registration and login
│
├── posts.py
│   └── Post creation and retrieval
│
├── error_handling.py
│   └── Database error handling
│
├── main.py
│   └── Main application execution
│
├── social_media.db
│   └── Local SQLite database (generated)
│
└── README.md
    └── Project documentation
```

## ⚙️ Getting Started

Follow these instructions to run the application on your local machine.

### Prerequisites

- Python 3.x installed
- Visual Studio Code or another Python editor
- SQLite3 (available through Python's standard library)

### Installation

#### Step 1: Clone the repository

```bash
git clone https://github.com/Adarshmishra87/Simple-social-media-applicarion.git
```

#### Step 2: Navigate to the project directory

```bash
cd Simple-social-media-applicarion
```

#### Step 3: Create the database

```bash
python database.py
```

This creates the `social_media.db` file and the required database tables.

#### Step 4: Run the application

```bash
python main.py
```

Your application is now running locally through the Python terminal.

## 📸 Application Preview

Screenshots of the application will be displayed below.

### User Registration & Login



### Post Creation



### Post Retrieval



> Replace these example image paths with screenshots of your actual application. Create a folder named `screenshots` and add the corresponding images.

## 🧠 What I Learned

Developing this project helped me gain practical experience in:

- Writing modular Python programs.
- Connecting Python with SQLite databases.
- Designing and managing relational database tables.
- Implementing user registration and authentication.
- Performing SQL `INSERT` and `SELECT` operations.
- Understanding password hashing.
- Handling database errors and debugging.
- Organizing a Python project into multiple modules.

## 🚀 Future Improvements

I plan to expand this project with the following features:

- 🎨 Develop a graphical user interface.
- 👤 Add user profile management.
- ❤️ Implement likes and comments.
- 🖼️ Support image sharing.
- 👥 Add follow and unfollow functionality.
- 🌐 Convert the offline application into an online web application using Flask.
- 🔐 Implement stronger password security.

## 🔐 Security Note

This project uses SHA-256 for password hashing as a learning exercise. SHA-256 is not recommended for storing passwords in production applications. For real-world projects, use a dedicated password-hashing algorithm such as `bcrypt` or `argon2`.

## 👨‍💻 Developer

<p>
  <b>Adarsh Mishra</b>
  <br>
  Aspiring Python Developer
  <br><br>
  <a href="[https://github.com/Adarshmishra87](https://github.com/Adarshmishra87)">
    <img src="[https://img.shields.io/badge/GitHub-Adarshmishra87-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Adarshmishra87-181717?style=for-the-badge&logo=github)" />
  </a>
</p>

**Project Repository:**  
[Simple Social Media Application](https://github.com/Adarshmishra87/Simple-social-media-applicarion)

***

<p align="center">
  ⭐ If you like this project, consider giving it a star!
  <br><br>
  <b>Built with Python ❤️</b>
  <br>
  © 2026 Adarsh Mishra
</p>
```
