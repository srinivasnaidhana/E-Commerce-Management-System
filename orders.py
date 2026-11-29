import pg8000.dbapi

conn = pg8000.dbapi.connect(
    host="localhost",
    port=5432,
    database="ecomatrix_db",
    user="postgres",
    password="SriniVas@234"
)
def create_orders():
    cur = conn.cursor()
    order_id = input("Enter the order id:")
    customer_id  = input("Enter the customer id:")
    order_date = input("Enter the order date:")
    order_status = input("Enter the order status:")
    shipping_address = input("Enter the shipping address:")
    cur.execute("""
    INSERT INTO orders
    (customer_id, order_date, order_status, shipping_address)
    VALUES (%s, %s, %s, %s)
    RETURNING order_id
""", (customer_id, order_date, order_status, shipping_address))
    order_id  = cur.fetchall()
    conn.commit()
    print(f'Order details are entered Sucessfully: {order_id}')
#create_orders()
#conn.close()

def fetch_orders():
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders where shipping_address = 'Maddilapalem,Visakhapatnam'")
    orders = cur.fetchall()
    print("Orders Details:")
    for order in orders:
        print(order)
#fetch_orders()
#conn.close()

def update_orders():
    cur = conn.cursor()
    order_id = input('Enter the order id to update:')
    customer_id = input('Enter the new customer id:')
    order_date = input('Enter the new order date:')
    order_status = input('Enter the new order status:')
    shipping_address = input('Enter the new shipping address:')
    cur.execute("""
        UPDATE orders
        SET customer_id = %s,
            order_date = %s,
            order_status = %s,
            shipping_address = %s
        WHERE order_id = %s
    """, (customer_id, order_date, order_status, shipping_address, order_id))
    conn.commit()
    print("Order details updated successfully.")
#update_orders()
#conn.close()

def delete_orders():
    cur = conn.cursor()
    order_id = input('Enter the order id to delete:')
    cur.execute("""
        DELETE FROM orders
        where order_id = %s
        """,(order_id,))
    conn.commit()
    print("Order details deleted successfully.")
delete_orders()
conn.close()
