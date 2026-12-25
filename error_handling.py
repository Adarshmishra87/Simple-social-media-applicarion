import hashlib
import sqlite3
def register_user(username,password,name):
    try:
        hashed_password=hashlib.sha256(password.encode()).hexdigest()
        conn=sqlite3.connect('social_media.db')
        cursor=conn.cursor()
        cursor.execute('''
        INSERT INTO users(username,password,name)
        VALUES(?,?,?)
        ''',(username,password,name))
        conn.commit()
    except sqlite3.Error as e:
        print(f'An error occurred:{e}')
    finally:
        conn.close()

def login_user(username,password):
    try:
        hashed_password=hashlib.sha256(password.encode()).hexdigest()
        conn=sqlite3.connect('social_media.db')
        cursor=conn.cursor()
        cursor.execute('''
        SELECT*FROM users 
        WHERE username=?AND password=?
        ''',(username,password))
        user=cursor.fetchone()
    except sqlite3.Error as e:
          print(f'An error occurred:{e}')
    finally:
        conn.close()
    if user:
        return user
    else:
        return None

def create_post(user_id,content):
    try:
        conn=sqlite3.connect('social_media.db')
        cursor=conn.cursor()
        cursor.execute('''
        INSERT INTO posts(user_id,content)
        VALUES(?,?)
        ''',(user_id,content))
        conn.commit()   
    except sqlite3.Error as e:
        print(f'An error occurred:{e}')
    finally:
        conn.close()

def get_posts():
    try:
        conn=sqlite3.connect('social_media.db')
        cursor=conn.cursor()
        cursor.execute('''
        SELECT users.name,posts.content,posts.timestamp
        FROM posts
        JOIN users ON posts.user_id=used.id
        ORDER BY posts.timestamp DESC
         ''')
        posts=cursor.fetchone()
    except sqlite3.Error as e:
        print(f'An error occurred:{e}')
    finally:
        conn.close()
        
    return posts