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

# Обязательно выключаем автокоммит
conn.autocommit = False

cursor = conn.cursor()

# Демонстрация небезопасной функции без транзакции
def make_order_unsafe(conn, user_id):
    cursor.execute(
        "UPDATE users SET balance = balance - 100 WHERE id = %s",
        (user_id,)
    )

    # имитация ошибки
    raise Exception("Something broke")

    cursor.execute(
        "INSERT INTO orders (user_id, product) VALUES (%s, 'Laptop')",
        (user_id,)
    )

    conn.commit()

# Теперь безопасный вариант
def make_order(conn, user_id):
    cursor = conn.cursor()

    try:
        cursor.execute("BEGIN;")

        cursor.execute(
            "UPDATE users SET balance = balance - 100 WHERE id = %s",
            (user_id,)
        )

        # имитация ошибки
        raise Exception("Something broke")

        cursor.execute(
            "INSERT INTO orders (user_id, product) VALUES (%s, 'Laptop')",
            (user_id,)
        )

        conn.commit()

    except Exception as e:
        conn.rollback()
        print("Transaction failed:", e)
