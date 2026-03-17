from databaser import Databaser

db = Databaser()

db.add_user("Ivan")
db.add_user("Anna")

db.add_order(1, "Laptop")
db.add_order(1, "Phone")
db.add_order(2, "Tablet")

print(db.get_user_orders())
