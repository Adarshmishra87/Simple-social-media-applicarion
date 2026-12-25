````markdown
<div align="center">

# 💻 Simple Social Media Application

### A beginner-friendly offline social network built with Python & SQLite

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Offline-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

<p>
  <b>Register. Log in. Post. Repeat.</b><br>
  A compact Python project that demonstrates authentication, database design, and post management — all without the internet.
</p>

<a href="https://github.com/Adarshmishra87/Simple-social-media-applicarion">
  <img src="https://img.shields.io/badge/View%20Repository-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

</div>

---

## 🌟 Why This Project Exists

Most social media apps hide their complexity behind sleek interfaces. This project strips that away.

The **Simple Social Media Application** is a Python-powered, offline social platform designed to show how the core pieces fit together:

- Users create accounts.
- Credentials are hashed before storage.
- Posts are saved to a local database.
- Content is retrieved and displayed through a terminal interface.

It is small enough to understand, but complete enough to teach real backend concepts.

---

## 📚 Table of Contents

- [✨ Features](#-features)
- [🛠️ Tech Stack](#️-tech-stack)
- [🏗️ How It Works](#️-how-it-works)
- [📁 Project Structure](#-project-structure)
- [⚙️ Getting Started](#️-getting-started)
- [📸 Application Preview](#-application-preview)
- [🧠 What I Learned](#-what-i-learned)
- [🚀 Roadmap](#-roadmap)
- [🔐 Security Note](#-security-note)
- [👨‍💻 Developer](#-developer)

---

## ✨ Features

<table>
  <tr>
    <td align="center" width="25%">
      <h3>👤</h3>
      <b>User Registration</b><br>
      <sub>Automatically generates user credentials.</sub>
    </td>
    <td align="center" width="25%">
      <h3>🔐</h3>
      <b>User Login</b><br>
      <sub>Authenticates registered users.</sub>
    </td>
    <td align="center" width="25%">
      <h3>🆔</h3>
      <b>Unique User IDs</b><br>
      <sub>Powered by SQLite AUTOINCREMENT.</sub>
    </td>
    <td align="center" width="25%">
      <h3>🔒</h3>
      <b>Password Hashing</b><br>
      <sub>Passwords are hashed with SHA-256.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="25%">
      <h3>📝</h3>
      <b>Create Posts</b><br>
      <sub>Publish text-based posts instantly.</sub>
    </td>
    <td align="center" width="25%">
      <h3>📚</h3>
      <b>View Posts</b><br>
      <sub>Retrieve previously saved posts.</sub>
    </td>
    <td align="center" width="25%">
      <h3>🗄️</h3>
      <b>Local Storage</b><br>
      <sub>All data stays in a local SQLite database.</sub>
    </td>
    <td align="center" width="25%">
      <h3>⚠️</h3>
      <b>Error Handling</b><br>
      <sub>Handles basic database errors gracefully.</sub>
    </td>
  </tr>
</table>

---

## 🛠️ Tech Stack

<div align="center">

| Technology | Purpose |
|:---:|:---|
| 🐍 **Python 3.x** | Core application logic |
| 🗄️ **SQLite3** | Local database storage |
| 🔒 **hashlib** | Password hashing with SHA-256 |
| 📜 **SQL** | Database queries and table management |
| 💻 **Visual Studio Code** | Development environment |

</div>

---

## 🏗️ How It Works

```text
┌─────────────────┐
│     main.py     │
│  Application    │
│    Entry Point  │
└────────┬────────┘
         │
         ├──────────────┐
         │              │
         ▼              ▼
┌─────────────────┐  ┌─────────────────┐
│    auth.py      │  │    posts.py     │
│  Register/Login │  │ Create/View     │
│                 │  │ Posts           │
└────────┬────────┘  └────────┬────────┘
         │                    │
         └─────────┬──────────┘
                   ▼
         ┌─────────────────┐
         │   database.py   │
         │  Tables & DB    │
         │   Connection    │
         └────────┬────────┘
                  ▼
         ┌─────────────────┐
         │ social_media.db │
         │   SQLite File   │
         └─────────────────┘
```

The project is split into focused modules:

- `main.py` controls the application flow.
- `auth.py` handles registration and login.
- `posts.py` manages post creation and retrieval.
- `database.py` creates and connects to the database.
- `error_handling.py` keeps database errors under control.

---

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

---

## ⚙️ Getting Started

### ✅ Prerequisites

- Python 3.x installed
- Visual Studio Code or another Python editor
- SQLite3, included with Python's standard library

### 🚀 Installation

#### 1. Clone the repository

```bash
git clone https://github.com/Adarshmishra87/Simple-social-media-applicarion.git
```

#### 2. Move into the project folder

```bash
cd Simple-social-media-applicarion
```

#### 3. Create the database

```bash
python database.py
```

This generates `social_media.db` and creates the required tables.

#### 4. Start the application

```bash
python main.py
```

The app runs directly in your terminal. No server, no browser, no internet required.

---

## 📸 Application Preview

> Add your own screenshots inside a `screenshots/` folder to bring this section to life.

### 👤 User Registration & Login

![User Registration and Login](screenshots/registration-login.png)

### 📝 Post Creation

![Post Creation](screenshots/post-creation.png)

### 📚 Post Retrieval

![Post Retrieval](screenshots/post-retrieval.png)

---

## 🧠 What I Learned

This project was built to turn textbook concepts into working code.

- 🧩 Writing modular Python programs
- 🔌 Connecting Python with SQLite databases
- 🗃️ Designing relational database tables
- 🔐 Implementing registration and authentication
- 📝 Performing SQL `INSERT` and `SELECT` operations
- 🔒 Understanding password hashing
- ⚠️ Handling database errors and debugging
- 📂 Organizing a project into clean, reusable modules

---

## 🚀 Roadmap

| Status | Feature |
|:---:|:---|
| ✅ | User registration and login |
| ✅ | Password hashing |
| ✅ | Create and view posts |
| ✅ | Local SQLite database |
| 🔜 | Graphical user interface |
| 🔜 | User profile management |
| 🔜 | Likes and comments |
| 🔜 | Image sharing |
| 🔜 | Follow and unfollow system |
| 🔜 | Flask-powered web version |
| 🔜 | Stronger password security |

---

## 🔐 Security Note

This project uses **SHA-256** for password hashing as a learning exercise.

SHA-256 is **not recommended for production password storage**. Real-world applications should use dedicated password-hashing algorithms such as **bcrypt** or **argon2**, along with salting and secure configuration.

---

## 👨‍💻 Developer

<div align="center">

### Adarsh Mishra

**Aspiring Python Developer**

<a href="https://github.com/Adarshmishra87">
  <img src="https://img.shields.io/badge/GitHub-Adarshmishra87-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

<br><br>

**Project Repository**  
[Simple Social Media Application](https://github.com/Adarshmishra87/Simple-social-media-applicarion)

</div>

---

<div align="center">

### ⭐ Enjoyed this project?

Give the repository a star — it means a lot.

<br>

<b>Built with Python ❤️</b>

<br><br>

© 2026 Adarsh Mishra

</div>
````
