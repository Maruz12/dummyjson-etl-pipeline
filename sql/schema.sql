CREATE TABLE IF NOT EXISTS carts (
    cart_id  INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    total DECIMAL(10, 2) NOT NULL,
    discounted_total DECIMAL(10, 2) NOT NULL,
    total_products DECIMAL(10, 2) NOT NULL,
    total_quantity DECIMAL(10, 2) NOT NULL,
    discount_amount DECIMAL(10, 2) NOT NULL,
    effective_discount_pct DECIMAL(10, 2) NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    cart_id INTEGER,
    product_id INTEGER,
    title VARCHAR(255) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    quantity INTEGER NOT NULL,
    total DECIMAL(10, 2) NOT NULL,
    discount_percentage DECIMAL(10, 2) NOT NULL,
    discounted_total DECIMAL(10, 2) NOT NULL,
    unit_discounted_price DECIMAL(10, 2) NOT NULL,
    savings DECIMAL(10, 2) NOT NULL,
    PRIMARY KEY (cart_id, product_id),
    FOREIGN KEY (cart_id) REFERENCES carts(cart_id) ON DELETE CASCADE
);