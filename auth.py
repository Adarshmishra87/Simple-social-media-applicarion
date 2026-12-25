# # this way used for websites manner to implementations
# import hashlib
# import sqlite3
# def register_user(username,password,name):

#     #we are making our password into encrptyed manner that's why we using sha256
    
#     hashed_password=hashlib.sha256(password.encode()).hexdigest()
#     conn=sqlite3.connect('social_media.db')
#     cursor=conn.cursor()
#     cursor.execute('''
#     INSERT INTO users(username,password,name)
#     VALUES(?,?,?)
#     ''',(username,hashed_password,name))
#     conn.commit()
#     conn.close()
# def login_user(username,password):
#     hashed_password=hashlib.sha256(password.encode()).hexdigest()
#     conn=sqlite3.connect('social_media.db')
#     cursor=conn.cursor()
#     cursor.execute('''
#     SELECT*FROM users
#     WHERE username=? AND password=?
#     ''',(username,hashed_password))
#     user=cursor.fetchone()
#     conn.close()
#         # agar user existed hua database pe to wo user return krdega
#     if user:
#         return user
#     else:
#         return None
        
    
# another manner to check the random users and userpasswords and ids

import hashlib
import sqlite3
import random
import string

def register_user():

    name = random.choice([
        "Rahul Sharma",
        "Amit Kumar",
        "Priya Singh",
        "Sneha Patel",
        "Arjun Verma",
        "Ananya Gupta",
        "Rohan Mehta"
    ])

    username = "user" + str(random.randint(1000, 9999))

    password = ''.join(random.choices(
        string.ascii_letters + string.digits + "@#$",
        k=8
    ))

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect('social_media.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO users(username,password,name)
    VALUES(?,?,?)
    ''', (username, hashed_password, name))

    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    print("Registration successful!")
    print("User ID:", user_id)
    print("Name:", name)
    print("Username:", username)
    print("Password:", password)

    return user_id, username, password


def login_user(username, password):

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = sqlite3.connect('social_media.db')
    cursor = conn.cursor()

    cursor.execute('''
    SELECT * FROM users
    WHERE username=? AND password=?
    ''', (username, hashed_password))

    user = cursor.fetchone()

    conn.close()

    if user:
        return user
    else:
        return None
