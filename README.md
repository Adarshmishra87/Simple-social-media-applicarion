<!-- <div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:3776AB,100:003B57&height=220&section=header&text=Simple%20Social%20Media&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Offline%20%E2%80%A2%20Python%20%E2%80%A2%20SQLite&descAlignY=60&descSize=20" width="100%" alt="Simple Social Media banner" />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=3776AB&center=true&vCenter=true&width=600&lines=Register.+Log+in.+Post.+Repeat.;Built+with+Python+%26+SQLite;100%25+Offline.+Zero+Dependencies." alt="Typing animation" />
</a>

<br><br>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Offline-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Dependencies-None-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
</p>

<p>
  <a href="#-quick-start"><b>Quick Start</b></a> •
  <a href="#-features"><b>Features</b></a> •
  <a href="#-architecture"><b>Architecture</b></a> •
  <a href="#-demo"><b>Demo</b></a> •
  <a href="#-roadmap"><b>Roadmap</b></a>
</p>

</div>

---

## 🌟 Overview

Most social apps hide their complexity behind polished interfaces. This project strips that away to show how a social platform really works under the hood.

**Simple Social Media Application** is a compact, terminal-based social network that covers the backend fundamentals:

- 🔐 **Authentication:** register and log in securely.
- 🗄️ **Persistence:** every user and post lives in a local SQLite database.
- 📝 **Content:** publish and read text posts.
- 🧱 **Clean design:** small, focused modules that are easy to read and extend.

> 💡 **Zero setup friction:** it uses only Python's standard library. No `pip install`, no server, no internet.

---

## ⚡ Quick Start

```bash
# 1. Clone
git clone https://github.com/Adarshmishra87/Simple-social-media-applicarion.git

# 2. Enter the project
cd Simple-social-media-applicarion

# 3. Create the database
python database.py

# 4. Launch the app
python main.py
```

**Requirements:** Python 3.x. That's it. `sqlite3` and `hashlib` ship with Python.

---

## ✨ Features

<table>
  <tr>
    <td align="center" width="25%">
      <h2>👤</h2>
      <b>Registration</b><br>
      <sub>Auto-generated credentials for new users</sub>
    </td>
    <td align="center" width="25%">
      <h2>🔐</h2>
      <b>Login</b><br>
      <sub>Authenticates registered users</sub>
    </td>
    <td align="center" width="25%">
      <h2>🆔</h2>
      <b>Unique IDs</b><br>
      <sub>SQLite <code>AUTOINCREMENT</code></sub>
    </td>
    <td align="center" width="25%">
      <h2>🔒</h2>
      <b>Hashed Passwords</b><br>
      <sub>SHA-256 via <code>hashlib</code></sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>📝</h2>
      <b>Create Posts</b><br>
      <sub>Publish text posts instantly</sub>
    </td>
    <td align="center">
      <h2>📚</h2>
      <b>View Posts</b><br>
      <sub>Read previously saved posts</sub>
    </td>
    <td align="center">
      <h2>🗄️</h2>
      <b>Local Storage</b><br>
      <sub>Everything stays on your machine</sub>
    </td>
    <td align="center">
      <h2>⚠️</h2>
      <b>Error Handling</b><br>
      <sub>Graceful handling of database errors</sub>
    </td>
  </tr>
</table>

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A([👤 User]) --> B[main.py<br/>Application entry point]
    B --> C[auth.py<br/>Register & Login]
    B --> D[posts.py<br/>Create & View Posts]
    C --> E[database.py<br/>Connection & Tables]
    D --> E
    C -.-> F[error_handling.py]
    D -.-> F
    E --> G[(social_media.db<br/>SQLite)]
```

### 📦 Module Responsibilities

| Module | Role |
|:---|:---|
| `main.py` | Controls application flow and user interaction |
| `auth.py` | Handles registration, login, and password hashing |
| `posts.py` | Creates and retrieves posts |
| `database.py` | Creates the database, tables, and connections |
| `error_handling.py` | Centralizes database error handling |

### 🗃️ Database Design

The database stores two kinds of data: **users** and **posts**. Each post belongs to a user.

```mermaid
erDiagram
    USERS ||--o{ POSTS : writes
    USERS {
        INTEGER user_id PK "AUTOINCREMENT"
        TEXT username
        TEXT password_hash "SHA-256"
    }
    POSTS {
        INTEGER post_id PK
        INTEGER user_id FK
        TEXT content
    }
```

> 📝 The diagram shows the conceptual design. Adjust column names to match your actual schema in `database.py`.

---

## 🎬 Demo

> 🖼️ Add your screenshots to a `screenshots/` folder to activate this section.

| 👤 Registration & Login | 📝 Post Creation | 📚 Post Retrieval |
|:---:|:---:|:---:|
| ![Registration and Login](screenshots/registration-login.png) | ![Post Creation](screenshots/post-creation.png) | ![Post Retrieval](screenshots/post-retrieval.png) |

<details>
<summary><b>💻 Example terminal session (illustrative)</b></summary>

```text
=== Simple Social Media ===
1. Register
2. Login
3. Exit

Choose an option: 1
Registration successful!
Your User ID: 1

Choose an option: 2
Login successful. Welcome!

1. Create Post
2. View Posts
3. Logout

Choose an option: 1
Write your post: Hello, world!
Post published ✅
```

</details>

---

## 📁 Project Structure

```text
Simple-social-media-application/
│
├── 📄 database.py         # Database and table creation
├── 📄 auth.py             # User registration and login
├── 📄 posts.py            # Post creation and retrieval
├── 📄 error_handling.py   # Database error handling
├── 📄 main.py             # Main application execution
├── 🗄️ social_media.db     # Local SQLite database (generated by database.py)
└── 📘 README.md           # Project documentation
```

---

## 🧠 What I Learned

| Skill | Hands-on Experience |
|:---|:---|
| 🧩 **Modular design** | Splitting a program into focused Python modules |
| 🔌 **Database connectivity** | Connecting Python to SQLite |
| 🗃️ **Relational design** | Designing and managing tables |
| 🔐 **Authentication** | Building registration and login flows |
| 📝 **SQL** | Writing `INSERT` and `SELECT` queries |
| 🔒 **Security basics** | Understanding password hashing |
| 🐞 **Debugging** | Handling database errors |

---

## 🚀 Roadmap

- [x] User registration and login
- [x] Password hashing
- [x] Create and view posts
- [x] Local SQLite database
- [ ] 🎨 Graphical user interface
- [ ] 👤 Profile management
- [ ] ❤️ Likes and comments
- [ ] 🖼️ Image sharing
- [ ] 👥 Follow / unfollow
- [ ] 🌐 Flask-powered web version
- [ ] 🔐 Stronger password security (bcrypt / argon2)

---

## 🔐 Security Note

> ⚠️ This project uses **SHA-256** for password hashing **as a learning exercise**.

SHA-256 is fast, which makes it a poor choice for storing passwords in production. Real applications should use a dedicated password-hashing algorithm such as **bcrypt** or **argon2**, with per-user salts.

---

## 🛟 Troubleshooting

<details>
<summary><b>❓ <code>python</code> is not recognized</b></summary>

Try `python3 main.py` instead, or confirm Python is installed and added to your PATH.

</details>

<details>
<summary><b>❓ <code>no such table</code> error</b></summary>

Run `python database.py` first to create the tables, then start `main.py`.

</details>

<details>
<summary><b>❓ <code>database is locked</code> error</b></summary>

Close any other program (such as a DB browser) that has `social_media.db` open.

</details>

<details>
<summary><b>❓ File not found when running scripts</b></summary>

Make sure you are inside the project folder (`cd Simple-social-media-applicarion`) before running the commands.

</details>

---

## 🤝 Contributing

Ideas and improvements are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**.

---

<div align="center">

## 👨‍💻 Developer

### Adarsh Mishra
**Python Developer**

<a href="https://github.com/Adarshmishra87">
  <img src="https://img.shields.io/badge/GitHub-Adarshmishra87-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

<br><br>

### ⭐ Enjoyed this project?
**Give it a star. It helps more than you think.**

<br>

<b>Built with Python ❤️</b>

© 2026 Adarsh Mishra

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:003B57,100:3776AB&height=120&section=footer" width="100%" alt="Footer wave" />

</div> -->



<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:3776AB,100:003B57&height=220&section=header&text=Simple%20Social%20Media&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Offline%20%E2%80%A2%20Python%20%E2%80%A2%20SQLite&descAlignY=60&descSize=20" width="100%" alt="Simple Social Media banner" />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=3776AB&center=true&vCenter=true&width=600&lines=Register.+Log+in.+Post.+Repeat.;Built+with+Python+%26+SQLite;100%25+Offline.+Zero+Dependencies." alt="Typing animation" />
</a>

<br><br>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Offline-lightgrey?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Dependencies-None-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
</p>

<p>
  <a href="#-quick-start"><b>Quick Start</b></a> •
  <a href="#-features"><b>Features</b></a> •
  <a href="#-architecture"><b>Architecture</b></a> •
  <a href="#-demo"><b>Demo</b></a> •
  <a href="#-roadmap"><b>Roadmap</b></a>
</p>

</div>

---

## 🌟 Overview

A clean, dependency-free Python project demonstrating authentication, relational database design, and modular backend architecture.

**Simple Social Media Application** is a compact, terminal-based social network that covers the backend fundamentals:

- 🔐 **Authentication:** register and log in with hashed passwords.
- 🗄️ **Persistence:** every user and post lives in a local SQLite database.
- 📝 **Content:** publish and read text posts.
- 🧱 **Clean design:** small, focused modules that are easy to read and extend.

> 💡 It uses only Python's standard library. No `pip install`, no server, no internet.

---

## ⚡ Quick Start

```bash
# 1. Clone
git clone https://github.com/Adarshmishra87/Simple-social-media-applicarion.git

# 2. Enter the project
cd Simple-social-media-applicarion

# 3. Create the database
python database.py

# 4. Launch the app
python main.py
```

**Requirements:** Python 3.x. That's it. `sqlite3` and `hashlib` ship with Python.

---

## ✨ Features

<table>
  <tr>
    <td align="center" width="25%">
      <h2>👤</h2>
      <b>Registration</b><br>
      <sub>Generates a unique username (e.g. <code>user1362</code>) and stores the user's name</sub>
    </td>
    <td align="center" width="25%">
      <h2>🔐</h2>
      <b>Login</b><br>
      <sub>Authenticates registered users</sub>
    </td>
    <td align="center" width="25%">
      <h2>🆔</h2>
      <b>Unique IDs</b><br>
      <sub>SQLite <code>AUTOINCREMENT</code></sub>
    </td>
    <td align="center" width="25%">
      <h2>🔒</h2>
      <b>Hashed Passwords</b><br>
      <sub>SHA-256 via <code>hashlib</code></sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>📝</h2>
      <b>Create Posts</b><br>
      <sub>Publish text posts instantly</sub>
    </td>
    <td align="center">
      <h2>📚</h2>
      <b>View Posts</b><br>
      <sub>Read previously saved posts</sub>
    </td>
    <td align="center">
      <h2>🗄️</h2>
      <b>Local Storage</b><br>
      <sub>Everything stays on your machine</sub>
    </td>
    <td align="center">
      <h2>⚠️</h2>
      <b>Error Handling</b><br>
      <sub>Graceful handling of database errors</sub>
    </td>
  </tr>
</table>

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A([👤 User]) --> B[main.py<br/>Application entry point]
    B --> C[auth.py<br/>Register & Login]
    B --> D[posts.py<br/>Create & View Posts]
    C --> E[database.py<br/>Connection & Tables]
    D --> E
    C -.-> F[error_handling.py]
    D -.-> F
    E --> G[(social_media.db<br/>SQLite)]
```

### 📦 Module Responsibilities

| Module | Role |
|:---|:---|
| `main.py` | Controls application flow and user interaction |
| `auth.py` | Handles registration, login, and password hashing |
| `posts.py` | Creates and retrieves posts |
| `database.py` | Creates the database, tables, and connections |
| `error_handling.py` | Centralizes database error handling |

### 🗃️ Database Design

The database has two tables, `users` and `posts`. SQLite also keeps an internal `sqlite_sequence` table to track `AUTOINCREMENT` values.

```mermaid
erDiagram
    USERS ||--o{ POSTS : writes
    USERS {
        INTEGER id PK "AUTOINCREMENT"
        TEXT username
        TEXT password "SHA-256 hash"
        TEXT name
    }
    POSTS {
        INTEGER id PK
        INTEGER user_id FK
        TEXT content
    }
```

> 📝 The `POSTS` columns are illustrative. Adjust them to match your actual schema in `database.py`.

---

## 🎬 Demo

> 🖼️ Add your screenshots to a `screenshots/` folder.

### 👤 Registration & Login

![Registration and Login](screenshots/registration-login.png)

### 📝 Post Creation

![Post Creation](screenshots/post-creation.png)

### 📚 Post Retrieval

![Post Retrieval](screenshots/post-retrieval.png)

### 🗄️ Database Preview

The `users` table stores a unique ID, an auto-generated username, a SHA-256 password hash, and the user's name. Passwords are never stored in plain text.

![Users table in SQLite](screenshots/database_userid_password_name.png)

| Column | Description |
|:---|:---|
| `id` | Unique user ID (`AUTOINCREMENT`) |
| `username` | Auto-generated username, such as `user1362` |
| `password` | SHA-256 hash of the password |
| `name` | The user's full name |

---

## 📁 Project Structure

```text
Simple-social-media-application/
│
├── 📄 database.py         # Database and table creation
├── 📄 auth.py             # User registration and login
├── 📄 posts.py            # Post creation and retrieval
├── 📄 error_handling.py   # Database error handling
├── 📄 main.py             # Main application execution
├── 🗄️ social_media.db     # Local SQLite database (generated by database.py)
├── 🖼️ screenshots/        # README images
└── 📘 README.md           # Project documentation
```

---

## 🧠 What I Learned

| Skill | Hands-on Experience |
|:---|:---|
| 🧩 **Modular design** | Splitting a program into focused Python modules |
| 🔌 **Database connectivity** | Connecting Python to SQLite |
| 🗃️ **Relational design** | Designing and managing tables |
| 🔐 **Authentication** | Building registration and login flows |
| 📝 **SQL** | Writing `INSERT` and `SELECT` queries |
| 🔒 **Security basics** | Understanding password hashing |
| 🐞 **Debugging** | Handling database errors |

---

## 🚀 Roadmap

- [x] User registration and login
- [x] Password hashing
- [x] Create and view posts
- [x] Local SQLite database
- [ ] 🎨 Graphical user interface
- [ ] 👤 Profile management
- [ ] ❤️ Likes and comments
- [ ] 🖼️ Image sharing
- [ ] 👥 Follow / unfollow
- [ ] 🔐 Stronger password security (salted hashing, bcrypt / argon2)

---

## 🔐 Security Note

> ⚠️ This project uses **SHA-256** for password hashing as a learning exercise.

SHA-256 is fast, which makes it a poor choice for storing passwords in production. Real applications should use a dedicated password-hashing algorithm such as **bcrypt** or **argon2**, with per-user salts.

---

## 🛟 Troubleshooting

<details>
<summary><b>❓ <code>python</code> is not recognized</b></summary>

Try `python3 main.py` instead, or confirm Python is installed and added to your PATH.

</details>

<details>
<summary><b>❓ <code>no such table</code> error</b></summary>

Run `python database.py` first to create the tables, then start `main.py`.

</details>

<details>
<summary><b>❓ <code>database is locked</code> error</b></summary>

Close any other program (such as a database viewer) that has `social_media.db` open.

</details>

<details>
<summary><b>❓ File not found when running scripts</b></summary>

Make sure you are inside the project folder (`cd Simple-social-media-applicarion`) before running the commands.

</details>

---

## 🤝 Contributing

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**.

---

<div align="center">

## 👨‍💻 Developer

### Adarsh Mishra
**Python Developer**

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/VS%20Code-007ACC?style=flat-square&logo=visualstudiocode&logoColor=white" />
</p>

<a href="https://github.com/Adarshmishra87">
  <img src="https://img.shields.io/badge/GitHub-Adarshmishra87-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

<br><br>

### ⭐ Enjoyed this project?
**Give it a star. It helps more than you think.**

<br>

<b>Built with Python ❤️</b>

© 2026 Adarsh Mishra

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:003B57,100:3776AB&height=120&section=footer" width="100%" alt="Footer wave" />

</div>
