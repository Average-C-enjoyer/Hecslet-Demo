import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


class Databaser:
    def __init__(self):
        self.conn = self._connect()
        self._create_tables()

    def _connect(self):
        return psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
        )

    def _create_tables(self):
        with self.conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    role TEXT DEFAULT 'user'
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER,
                    product TEXT,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            """)

        self.conn.commit()

    # Users CRUD
    def add_user(self, name, email):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s)",
                (name, email)
            )
        self.conn.commit()

    def get_user(self, user_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM users WHERE id = %s",
                (user_id,)
            )
            return cursor.fetchone()

    def get_all_users(self):
        with self.conn.cursor() as cursor:
            cursor.execute("SELECT * FROM users")
            return cursor.fetchall()

    def update_user(self, user_id, name, email):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "UPDATE users SET name = %s, email = %s WHERE id = %s",
                (name, email, user_id)
            )
        self.conn.commit()

    def delete_user(self, user_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM users WHERE id = %s",
                (user_id,)
            )
        self.conn.commit()

    def update_user_role(self, user_id, role):
        """
        ⚠️ УЯЗВИМОСТЬ:
        Любой пользователь может повысить себе роль до admin
        Нет проверки прав вызывающего
        """
        with self.conn.cursor() as cursor:
            cursor.execute(
                "UPDATE users SET role = %s WHERE id = %s",
                (role, user_id)
            )
        self.conn.commit()

    # Orders CRUD
    def add_order(self, user_id, product):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO orders (user_id, product) VALUES (%s, %s)",
                (user_id, product)
            )
        self.conn.commit()

    def get_order(self, order_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM orders WHERE id = %s",
                (order_id,)
            )
            return cursor.fetchone()

    def get_all_orders(self):
        with self.conn.cursor() as cursor:
            cursor.execute("SELECT * FROM orders")
            return cursor.fetchall()

    def update_order(self, order_id, product):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "UPDATE orders SET product = %s WHERE id = %s",
                (product, order_id)
            )
        self.conn.commit()

    def delete_order(self, order_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM orders WHERE id = %s",
                (order_id,)
            )
        self.conn.commit()

    # Типа бизнес-логика
    def get_user_orders(self, user_id):
               with self.conn.cursor() as cursor:
            cursor.execute("""
                SELECT users.name, orders.product
                FROM users
                JOIN orders ON users.id = orders.user_id
                WHERE users.id = %s
            """, (user_id,))
            return cursor.fetchall()

    def close(self):
        self.conn.close()
