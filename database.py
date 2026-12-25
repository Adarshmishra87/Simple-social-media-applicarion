# import sqlite3
# conn=sqlite3.connect('social_media.db')
# cursor=conn.cursor()

# cursor.execute('''
# CREATE TABLE users(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# user TEXT,
# password TEXT,
# name TEXT
# )
# ''')
# cursor.execute('''
# CREATE TABLE posts(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# user_id INTEGER,
# content TEXT,
# timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
# )
# ''')
# conn.commit()
# conn.close()


import sqlite3

conn=sqlite3.connect('social_media.db')
cursor=conn.cursor()

cursor.execute('''
CREATE TABLE users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT,
name TEXT
)
''')

cursor.execute('''
CREATE TABLE posts(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
content TEXT,
timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()
conn.close()

print("Database created successfully!")
