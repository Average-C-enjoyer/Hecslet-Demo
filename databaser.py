import sqlite3

class Databaser:
    def __init__(self, db_name="demo.db"):
        self.db_name = db_name
        self._create_tables()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def _create_tables(self):
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT
            )
            """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                product TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
            """)

        conn.commit()
        conn.close()

    def add_user(self, name, email):
        conn = self._connect()
        cursor = conn.cursor()

        query = f"""
            INSERT INTO users (name, email)
            VALUES ('{name}', '{email}')
            """

        print("Executing query:", query)

        cursor.execute(query)
        conn.commit()
        conn.close()

    def add_order(self, user_id, product):
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO orders (user_id, product) VALUES (?, ?)", (user_id, product))
        conn.commit()
        conn.close()

    def get_user_orders(self):
        conn = self._connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT users.name, orders.product
            FROM users
            JOIN orders ON users.id = orders.user_id
            """)

        data = cursor.fetchall()
        conn.close()
        return data
