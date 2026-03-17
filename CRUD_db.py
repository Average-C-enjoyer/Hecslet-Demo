import sqlite3

conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

# Функция для инициализации БД (C - create)
def create_db():
    cursor.execute("CREATE TABLE IF NOT EXISTS student (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
    conn.commit()

# Функция для добавления записи (C - create)
def add_student(name, age):
    cursor.execute("INSERT INTO student (name, age) VALUES (?, ?)", (name, age))
    conn.commit()

# Функция для получения всех записей (R - read)
def get_all_students():
    cursor.execute("SELECT * FROM student")
    return cursor.fetchall()

# Функция для получения одной записи (R - read)
def get_student_by_id(name):
    cursor.execute("SELECT * FROM student WHERE name=?", (name,))
    return cursor.fetchone()

# Функция для обновления записи (U - update)
def update_student(name, age):
    cursor.execute("UPDATE student SET age=? WHERE name=?", (age, name))
    conn.commit()

# Функция для удаления записи (D - delete)
def delete_student(name):
    cursor.execute("DELETE FROM student WHERE name=?", (name,))
    conn.commit()

# Пример использования функций
create_db()
add_student("John Doe", 20)
add_student("Jane Doe", 21)
print(get_all_students())
print(get_student_by_id("John Doe"))
update_student("John Doe", 22)
delete_student("Jane Doe")
print(get_all_students())
