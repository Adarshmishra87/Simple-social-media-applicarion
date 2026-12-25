import sqlite3
def create_post(user_id,content):
    conn=sqlite3.connect('social_media.db')
    cursor=conn.cursor()
    cursor.execute('''
    INSERT into posts(user_id,content)
    VALUES(?,?)
    ''',(user_id,content))
    conn.commit()
    conn.close()

def get_posts():
    conn=sqlite3.connect('social_media.db')
    cursor=conn.cursor()
    cursor.execute('''
    SELECT users.name,posts.content,posts.timestamp
    FROM posts
    JOIN users ON posts.user_id=users.id
    ORDER BY posts.timestamp DESC
    ''')

    posts=cursor.fetchall()
    conn.close()

    return posts