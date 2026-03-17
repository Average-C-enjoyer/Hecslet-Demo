import sqlite3

conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")
conn.commit()

cursor.execute("""
INSERT INTO users (name, age) VALUES ('John', 25)
""")
conn.commit()

cursor.execute("""
SELECT * FROM users
""")
print(cursor.fetchall())

conn.close()
