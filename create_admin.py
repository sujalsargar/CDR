from werkzeug.security import generate_password_hash
from database.db import get_connection

username = "admin"
password = "admin123"

hashed_password = generate_password_hash(password)

conn = get_connection()
cursor = conn.cursor()

cursor.execute(
    """
    INSERT INTO users(username,password)
    VALUES(%s,%s)
    """,
    (username, hashed_password)
)

conn.commit()

cursor.close()
conn.close()

print("Admin User Created")