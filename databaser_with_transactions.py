import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


class Databaser:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
        )
        # Отключаем автоматическое подтверждение транзакций
        self.conn.autocommit = False
        self._create_tables()

    # ---------------- INIT ----------------

    def _create_tables(self):
        with self.conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    name TEXT,
                    balance INTEGER
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    name TEXT,
                    price INTEGER,
                    stock INTEGER
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER,
                    product_id INTEGER,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)

        self.conn.commit()

    # ---------------- SIMPLE METHODS ----------------

    def add_user(self, name, balance):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, balance) VALUES (%s, %s)",
                (name, balance)
            )
        self.conn.commit()

    def add_product(self, name, price, stock):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO products (name, price, stock) VALUES (%s, %s, %s)",
                (name, price, stock)
            )
        self.conn.commit()

    def get_user(self, user_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, balance FROM users WHERE id = %s",
                (user_id,)
            )
            return cursor.fetchone()

    def get_product(self, product_id):
        with self.conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, price, stock FROM products WHERE id = %s",
                (product_id,)
            )
            return cursor.fetchone()

    # ---------------- TRANSACTION API ----------------

    def create_order(self, user_id, product_id, quantity):
        """
        Главный демонстрационный метод:
        - проверяет баланс
        - проверяет склад
        - списывает деньги
        - уменьшает stock
        - создаёт заказ

        Всё внутри транзакции
        """

        cursor = self.conn.cursor()

        try:
            # Явно начинаем транзакцию
            cursor.execute("BEGIN;")

            # 1. Получаем пользователя
            cursor.execute(
                "SELECT balance FROM users WHERE id = %s FOR UPDATE",
                (user_id,)
            )
            user = cursor.fetchone()

            if not user:
                raise Exception("User not found")

            balance = user[0]

            # 2. Получаем продукт
            cursor.execute(
                "SELECT price, stock FROM products WHERE id = %s FOR UPDATE",
                (product_id,)
            )
            product = cursor.fetchone()

            if not product:
                raise Exception("Product not found")

            price, stock = product

            total_price = price * quantity

            # 3. Проверки
            if balance < total_price:
                raise Exception("Not enough balance")

            if stock < quantity:
                raise Exception("Not enough stock")

            # Имитация случайной ошибки
            import random
            if random.random() < 0.2:
                raise Exception("Random failure during transaction")

            # 4. Обновляем баланс
            cursor.execute(
                "UPDATE users SET balance = balance - %s WHERE id = %s",
                (total_price, user_id)
            )

            # 5. Обновляем склад
            cursor.execute(
                "UPDATE products SET stock = stock - %s WHERE id = %s",
                (quantity, product_id)
            )

            # 6. Создаём заказ
            cursor.execute(
                "INSERT INTO orders (user_id, product_id) VALUES (%s, %s)",
                (user_id, product_id)
            )

            # Завершаем транзакцию
            self.conn.commit()

            print("Order created successfully")

        except Exception as e:
            # Откат ВСЕГО
            self.conn.rollback()
            print("Transaction failed:", e)

        finally:
            cursor.close()

    # ---------------- DEBUG ----------------

    def get_all_orders(self):
        with self.conn.cursor() as cursor:
            cursor.execute("""
                SELECT users.name, products.name
                FROM orders
                JOIN users ON users.id = orders.user_id
                JOIN products ON products.id = orders.product_id
            """)
            return cursor.fetchall()

    def close(self):
        self.conn.close()
