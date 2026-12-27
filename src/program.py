import requests
import pandas as pd
import os
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv

def extract(url):
    data = []
    skip = 0
    limit = 30
    while True:
        paramas = {"limit" : limit, "skip" : skip}
        response = requests.get(url, params=paramas, timeout=10)
        response.raise_for_status()
        res = response.json()
        data.extend(res.get("carts"))
        skip += limit
        if len(data) < skip:
            break

    return data

def transform(raw_data):
    if not raw_data:
        return pd.DataFrame(), pd.DataFrame()

    carts = []
    products = []

    for x in raw_data:
        carts.append({
            'cart_id' : x.get("id"),
            'user_id' : x.get('userId'),
            'total' : x.get('total'),
            'discounted_total' : x.get('discountedTotal'),
            'total_products' : x.get('totalProducts'),
            'total_quantity' : x.get('totalQuantity')
        })

        pr = x.get('products')
        if not pr:
            continue

        for y in pr:
            products.append({
                'cart_id' : x.get("id"),
                'product_id' : y.get("id"),
                'title' : y.get('title'),
                'price' : y.get('price'),
                'quantity' : y.get('quantity'),
                'total' : y.get('total'),
                'discount_percentage' : y.get('discountPercentage'),
                'discounted_total' : y.get('discountedTotal')

            })

    cart = pd.DataFrame(carts)
    product = pd.DataFrame(products)

    product = product.drop_duplicates(subset=['cart_id', 'product_id'])
    product = product.dropna(subset=['cart_id', 'product_id'])
    product = product[(product['price'] > 0) & (product['quantity'] > 0)]
    product['unit_discounted_price'] = product['discounted_total'] / product['quantity']
    product['savings'] = product['total'] - product['discounted_total']

    cart = cart.drop_duplicates(subset=['cart_id'])
    cart = cart[(cart['total_products'] > 0) & (cart['total_quantity'] > 0)]
    cart['total'] = cart['total'].astype(float)
    cart['discounted_total'] = cart['discounted_total'].astype(float)
    cart['discount_amount'] = cart['total'] - cart['discounted_total']
    cart['effective_discount_pct'] = cart['discount_amount'] / cart['total'] * 100

    return product, cart


def load(data1, data2, on):
    if data1.empty or data2.empty:
        return

    products = data1.itertuples(index=False, name=None)
    carts = data2.itertuples(index=False, name=None)

    conn = psycopg2.connect(on)

    
    carts_insert = """
        INSERT INTO carts (cart_id, user_id, total, discounted_total, total_products, total_quantity, discount_amount, effective_discount_pct)
        VALUES %s
        ON CONFLICT(cart_id) DO UPDATE SET
        user_id = EXCLUDED.user_id,
        total = EXCLUDED.total,
        discounted_total = EXCLUDED.discounted_total,
        total_products = EXCLUDED.total_products,
        total_quantity = EXCLUDED.total_quantity,
        discount_amount = EXCLUDED.discount_amount,
        effective_discount_pct = EXCLUDED.effective_discount_pct
    """

    products_insert = """
            INSERT INTO products (cart_id, product_id, title, price, quantity, total, discount_percentage, discounted_total, unit_discounted_price, savings)
            VALUES %s
            ON CONFLICT(cart_id, product_id) DO UPDATE SET
            title = EXCLUDED.title,
            price = EXCLUDED.price,
            quantity = EXCLUDED.quantity,
            total = EXCLUDED.total,
            discount_percentage = EXCLUDED.discount_percentage,
            discounted_total = EXCLUDED.discounted_total,
            unit_discounted_price = EXCLUDED.unit_discounted_price,
            savings = EXCLUDED.savings
        """
    
    try:
        with conn:
            with conn.cursor() as cur:
                execute_values(cur, carts_insert, carts)
                execute_values(cur, products_insert, products)
    finally:
        conn.close()

if __name__ == '__main__':
    url = 'https://dummyjson.com/carts'
    load_dotenv()
    c = extract(url)
    d1, d2 = transform(c)
    load(d1, d2, os.getenv('DATABASE_URL'))

    