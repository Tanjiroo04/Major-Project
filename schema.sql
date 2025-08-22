DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS order_items;

CREATE TABLE items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    price REAL NOT NULL,
    image_url TEXT
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT NOT NULL,
    total REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'Placed',
    created_at TEXT NOT NULL
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(item_id) REFERENCES items(id)
);

INSERT INTO items (name, description, price, image_url) VALUES
('Margherita Pizza', 'Classic cheese & tomato', 199.00, 'static/images/pizza.jpeg'),
('Veg Burger', 'Crispy patty, lettuce, sauce', 79.00, 'static/images/burger.jpeg'),
('Masala Dosa', 'Crispy dosa with potato masala', 129.00, 'static/images/masala_dosa.jpeg'),
('Paneer Tikka', 'Spiced paneer cubes', 169.00, 'static/images/paneer_tikka.jpeg'),
('Gulab Jamun', 'Soft milk-solid dumplings in syrup', 59.00, 'static/images/gulab_jamun.jpeg');
