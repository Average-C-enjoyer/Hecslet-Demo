import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)

cur = conn.cursor()

cur.execute(
        """CREATE TABLE users (
            id SERIAL PRIMARY KEY, 
            name VARCHAR(255) NOT NULL, 
            email VARCHAR(255) UNIQUE NOT NULL
            )""")

cur.execute("INSERT INTO users (name, email) VALUES (%s, %s)", ("John Doe", "a1@b2.c3"))
conn.commit()

cur.execute("SELECT * FROM users")
rows = cur.fetchall()
for row in rows:
    print(row)

conn.close()
