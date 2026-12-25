# import sqlite3
# from auth import register_user, login_user
# from posts import create_post, get_posts

# # User Registration
# register_user("john123", "password123", "John")

# # User Login
# user = login_user("john123", "password123")

# if user:
#     print("Login successful!")

#     # Create a post
#     create_post(user[0], "Hello! Welcome to my social media.")

#     # Retrieve posts
#     posts = get_posts()

#     print("\nAll Posts:")

#     for post in posts:
#         print(post)

# else:
#     print("Login failed!")


from auth import register_user, login_user
from posts import create_post, get_posts

# Automatic User Registration
user_id, username, password = register_user()

# User Login
user = login_user(username, password)

if user:
    print("\nLogin successful!")

    # Create a post
    create_post(user[0], "Hello! Welcome to my social media.")

    # Retrieve posts
    posts = get_posts()

    print("\nAll Posts:")

    for post in posts:
        print(post)

else:
    print("Login failed!")
