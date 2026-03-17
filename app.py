from flask import Flask, render_template, request, redirect
from databaser import Databaser

app = Flask(__name__)
db = Databaser()

# Рендер страницы с формой регистрации
@app.route("/")
def index():
    return render_template("index.html")


# Обработка формы
@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name")
    email = request.form.get("email")

    db.add_user(name, email)

    return redirect("/orders")
   
@app.route("/orders")
def orders_page():
    orders = db.get_user_orders()
    return render_template("orders.html", orders=orders)


@app.route("/add_order", methods=["POST"])
def add_order():
    user_id = request.form.get("user_id")
    product = request.form.get("product")

    db.add_order(user_id, product)

    return redirect("/orders")

if __name__ == "__main__":
    app.run(debug=True)
