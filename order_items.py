import pg8000.dbapi

conn = pg8000.dbapi.connect(
    host="localhost",
    port=5432,
    database="ecomatrix_db",
    user="postgres",
    password="SriniVas@234"
)
def create_order_items():
    cur = conn.cursor()
    order_id = input('Enter the order item id:')
    product_id = input('Enter the product id:')
    quantity = input('Enter the quantity:')
    unit_price = input('Enter the unit Price:')
    discount = input('Enter the discount:')
    subtotal = input('Enter the Subcount:')
    item_status = input('Enter the item_status:')
    cur.execute("""
        INSERT INTO Order_items
        ( order_id, product_id, quantity, unit_price,discount, subtotal, item_status)
        VALUES ( %s, %s, %s, %s, %s, %s, %s)
        RETURNING order_item_id
    """, ( order_id, product_id, quantity, unit_price, discount, subtotal, item_status))
    order_item_id = cur.fetchall()
    conn.commit()
    print(f'Order item details are entered: {order_item_id}')
#reate_order_items()
#conn.close()
def fetch_order_items():
    cur = conn.cursor()
    cur.execute("""
    select * from order_items""")
    order_items = cur.fetchall()
    print("Order Items Details:")
    for order_item in order_items:
        print(order_item)
#fetch_order_items()
#conn.close()

def update_order_items():
    cur = conn.cursor()
    order_item_id = input('Enter the order item id to update:')
    order_id = input('Enter the new order id:')
    product_id = input('Enter the new product id:')
    quantity = input('Enter the new quantity:')
    unit_price = input('Enter the new unit price:')
    discount = input('Enter the new discount:')
    subtotal = input('Enter the new subtotal:')
    item_status = input('Enter the new item status:')

    cur.execute("""
        UPDATE order_items
        SET order_id = %s,
            product_id = %s,
            quantity = %s,
            unit_price = %s,
            discount = %s,
            subtotal = %s,
            item_status = %s
        WHERE order_item_id = %s
    """, (order_id, product_id, quantity, unit_price, discount, subtotal, item_status, order_item_id))
    
    conn.commit()
    print("Order item details updated successfully.")
#update_order_items()
#conn.commit()

def delete_order_items():
    cur = conn.cursor()
    order_item_id = input('Enter the order item id to delete:')
    cur.execute("""
        DELETE FROM order_items
        WHERE order_item_id = %s
        """, (order_item_id,))
    conn.commit()
delete_order_items()
conn.commit()
