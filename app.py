from flask import Flask, render_template, session, redirect, url_for, request

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for sessions

menu_items = [
    {"id": 1, "name": "Margherita Pizza", "price": 199, "image_url": "pizza.jpeg"},
    {"id": 2, "name": "Veg Burger", "price": 79, "image_url": "burger.jpeg"},
    {"id": 3, "name": "Masala Dosa", "price": 129, "image_url": "dosa.jpg"},
    {"id": 4, "name": "Paneer Tikka", "price": 169, "image_url": "paneer.jpeg"},
    {"id": 5, "name": "Gulab Jamun", "price": 59, "image_url": "gulab.jpeg"},
]




@app.route("/")
def index():
    return render_template("index.html")

@app.route("/menu")
def menu():
    return render_template("menu.html", items=menu_items)

# Add item to cart
@app.route("/add_to_cart/<int:item_id>")
def add_to_cart(item_id):
    item = next((i for i in menu_items if i["id"] == item_id), None)
    if item:
        cart = session.get("cart", [])
        for c in cart:
            if c["id"] == item_id:
                c["quantity"] += 1
                break
        else:
            cart.append({"id": item["id"], "name": item["name"], "price": item["price"], "quantity": 1})
        session["cart"] = cart
    return redirect(url_for("cart"))

# Cart page
@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])
    total = sum(item["price"] * item["quantity"] for item in cart_items)
    return render_template("cart.html", cart_items=cart_items, total=total)

# Remove item
@app.route("/remove_from_cart/<int:item_id>", methods=["POST"])
def remove_from_cart(item_id):
    cart = session.get("cart", [])
    cart = [item for item in cart if item["id"] != item_id]
    session["cart"] = cart
    return redirect(url_for("cart"))

# Checkout page
@app.route("/checkout")
def checkout():
    return "<h1>Checkout Page - Work in Progress 🛒</h1>"

if __name__ == "__main__":
    app.run(debug=True)
