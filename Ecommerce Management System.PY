import psycopg

conn = psycopg.connect(
    host="localhost",
    dbname="ecomatrix_db",
    user="postgres",
    password="SriniVas@234",
    port=5432
)

def print_rows(title, rows):
    """Print a list of rows under a heading."""
    print(f"\n{title}")
    if not rows:
        print("No records found.")
        return
    for row in rows:
        print(row)

def create_customers():
    cur = conn.cursor()
    first_name = input('Enter the first name: ')
    last_name = input('Enter the last name: ')
    email = input('Enter the email: ')
    phone = input('Enter the phone number: ')
    address = input('Enter the address: ')
    city = input('Enter the city: ')
    state = input('Enter the state: ')
    pincode = input('Enter the pincode: ')

    cur.execute("""
        INSERT INTO customers
        (first_name, last_name, email, phone, address, city, state, pincode)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING customer_id
    """, (first_name, last_name, email, phone, address, city, state, pincode))

    customer_id = cur.fetchone()
    conn.commit()
    print(f'Customer entered successfully: {customer_id}')
    cur.close()


def fetch_customers():
    print("""
    1. All customers
    2. Customers by city
    3. Customer by email
    4. Customers whose city starts with a letter
    5. Customers with their orders (join)
    """)
    choice = input("Enter your choice: ").strip()
    cur = conn.cursor()

    if choice == '1':
        cur.execute("SELECT * FROM customers")
    elif choice == '2':
        city = input("Enter the city: ")
        cur.execute("SELECT * FROM customers WHERE city = %s", (city,))
    elif choice == '3':
        email = input("Enter the email: ")
        cur.execute("SELECT * FROM customers WHERE email = %s", (email,))
    elif choice == '4':
        letter = input("Enter the starting letter(s): ")
        cur.execute("SELECT * FROM customers WHERE city LIKE %s", (letter + '%',))
    elif choice == '5':
        cur.execute("""
            SELECT * FROM customers c
            JOIN orders o ON c.customer_id = o.customer_id
        """)
    else:
        print("Invalid choice.")
        cur.close()
        return

    print_rows("Customer Details:", cur.fetchall())
    cur.close()


def update_customers():
    cur = conn.cursor()
    customer_id = input('Enter the customer id: ')
    state = input('Enter the new state: ')
    address = input('Enter the new address: ')
    pincode = input('Enter the new pincode: ')
    city = input('Enter the new city: ')

    cur.execute("""
        UPDATE customers
        SET state = %s,
            address = %s,
            pincode = %s,
            city = %s
        WHERE customer_id = %s
        RETURNING customer_id
    """, (state, address, pincode, city, customer_id))

    result = cur.fetchone()
    conn.commit()
    if result:
        print(f'Customer with id {result[0]} updated successfully.')
    else:
        print(f'No customer found with id {customer_id}.')
    cur.close()


def delete_customers():
    cur = conn.cursor()
    customer_id = input('Enter the customer id to delete: ')
    cur.execute("""
        DELETE FROM customers
        WHERE customer_id = %s
        RETURNING customer_id
    """, (customer_id,))

    result = cur.fetchone()
    conn.commit()
    if result:
        print(f'Customer with id {result[0]} deleted successfully.')
    else:
        print(f'No customer found with id {customer_id}.')
    cur.close()

def create_categories():
    cur = conn.cursor()
    category_id = input('Enter the category id: ')
    category_name = input('Enter the category name: ')
    description = input('Enter the description: ')
    category_status = input('Enter the category status: ')
    image_url = input('Enter the image url: ')

    cur.execute("""
        INSERT INTO categories
        (category_id, category_name, description, category_status, image_url)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING category_id
    """, (category_id, category_name, description, category_status, image_url))

    result = cur.fetchall()
    conn.commit()
    print(f'Category details are entered: {result}')
    cur.close()


def fetch_categories():
    print("""
    1. All categories
    2. Active categories only
    """)
    choice = input("Enter your choice: ").strip()
    cur = conn.cursor()

    if choice == '1':
        cur.execute("SELECT * FROM categories")
    elif choice == '2':
        cur.execute("SELECT * FROM categories WHERE category_status = 'active'")
    else:
        print("Invalid choice.")
        cur.close()
        return

    print_rows("Categories Details:", cur.fetchall())
    cur.close()


def update_categories():
    cur = conn.cursor()
    category_id = input('Enter the category id to update: ')
    category_name = input('Enter the new category name: ')
    description = input('Enter the new description: ')
    category_status = input('Enter the new category status: ')
    image_url = input('Enter the new image url: ')

    cur.execute("""
        UPDATE categories
        SET category_name = %s,
            description = %s,
            category_status = %s,
            image_url = %s
        WHERE category_id = %s
        RETURNING category_id
    """, (category_name, description, category_status, image_url, category_id))

    result = cur.fetchone()
    conn.commit()
    if result:
        print("Category details updated successfully.")
    else:
        print(f'No category found with id {category_id}.')
    cur.close()


def delete_categories():
    cur = conn.cursor()
    category_id = input('Enter the category id to delete: ')
    cur.execute("""
        DELETE FROM categories
        WHERE category_id = %s
        RETURNING category_id
    """, (category_id,))

    result = cur.fetchall()
    conn.commit()
    if result:
        print(f'Category details are deleted: {result}')
    else:
        print(f'No category found with id {category_id}.')
    cur.close()

def create_orders():
    cur = conn.cursor()
    customer_id = input("Enter the customer id: ")
    order_date = input("Enter the order date (YYYY-MM-DD): ")
    order_status = input("Enter the order status: ")
    shipping_address = input("Enter the shipping address: ")

    cur.execute("""
        INSERT INTO orders
        (customer_id, order_date, order_status, shipping_address)
        VALUES (%s, %s, %s, %s)
        RETURNING order_id
    """, (customer_id, order_date, order_status, shipping_address))

    order_id = cur.fetchall()
    conn.commit()
    print(f'Order details are entered successfully: {order_id}')
    cur.close()


def fetch_orders():
    print("""
    1. All orders
    2. Orders by shipping address
    """)
    choice = input("Enter your choice: ").strip()
    cur = conn.cursor()

    if choice == '1':
        cur.execute("SELECT * FROM orders")
    elif choice == '2':
        address = input("Enter the shipping address: ")
        cur.execute("SELECT * FROM orders WHERE shipping_address = %s", (address,))
    else:
        print("Invalid choice.")
        cur.close()
        return

    print_rows("Orders Details:", cur.fetchall())
    cur.close()


def update_orders():
    cur = conn.cursor()
    order_id = input('Enter the order id to update: ')
    customer_id = input('Enter the new customer id: ')
    order_date = input('Enter the new order date: ')
    order_status = input('Enter the new order status: ')
    shipping_address = input('Enter the new shipping address: ')

    cur.execute("""
        UPDATE orders
        SET customer_id = %s,
            order_date = %s,
            order_status = %s,
            shipping_address = %s
        WHERE order_id = %s
        RETURNING order_id
    """, (customer_id, order_date, order_status, shipping_address, order_id))

    result = cur.fetchone()
    conn.commit()
    if result:
        print("Order details updated successfully.")
    else:
        print(f'No order found with id {order_id}.')
    cur.close()


def delete_orders():
    cur = conn.cursor()
    order_id = input('Enter the order id to delete: ')
    cur.execute("""
        DELETE FROM orders
        WHERE order_id = %s
        RETURNING order_id
    """, (order_id,))

    result = cur.fetchone()
    conn.commit()
    if result:
        print("Order details deleted successfully.")
    else:
        print(f'No order found with id {order_id}.')
    cur.close()

def create_order_items():
    cur = conn.cursor()
    order_id = input('Enter the order id: ')
    product_id = input('Enter the product id: ')
    quantity = input('Enter the quantity: ')
    unit_price = input('Enter the unit price: ')
    discount = input('Enter the discount: ')
    subtotal = input('Enter the subtotal: ')
    item_status = input('Enter the item status: ')

    cur.execute("""
        INSERT INTO order_items
        (order_id, product_id, quantity, unit_price, discount, subtotal, item_status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING order_item_id
    """, (order_id, product_id, quantity, unit_price, discount, subtotal, item_status))

    order_item_id = cur.fetchall()
    conn.commit()
    print(f'Order item details are entered: {order_item_id}')
    cur.close()


def fetch_order_items():
    cur = conn.cursor()
    cur.execute("SELECT * FROM order_items")
    print_rows("Order Items Details:", cur.fetchall())
    cur.close()


def update_order_items():
    cur = conn.cursor()
    order_item_id = input('Enter the order item id to update: ')
    order_id = input('Enter the new order id: ')
    product_id = input('Enter the new product id: ')
    quantity = input('Enter the new quantity: ')
    unit_price = input('Enter the new unit price: ')
    discount = input('Enter the new discount: ')
    subtotal = input('Enter the new subtotal: ')
    item_status = input('Enter the new item status: ')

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
        RETURNING order_item_id
    """, (order_id, product_id, quantity, unit_price, discount,
          subtotal, item_status, order_item_id))

    result = cur.fetchone()
    conn.commit()
    if result:
        print("Order item details updated successfully.")
    else:
        print(f'No order item found with id {order_item_id}.')
    cur.close()


def delete_order_items():
    cur = conn.cursor()
    order_item_id = input('Enter the order item id to delete: ')
    cur.execute("""
        DELETE FROM order_items
        WHERE order_item_id = %s
        RETURNING order_item_id
    """, (order_item_id,))

    result = cur.fetchone()
    conn.commit()
    if result:
        print("Order item deleted successfully.")
    else:
        print(f'No order item found with id {order_item_id}.')
    cur.close()

def create_payments():
    cur = conn.cursor()
    payment_id = input("Enter the payment id: ")
    order_id = input("Enter the order id: ")
    payment_date = input("Enter the payment date (YYYY-MM-DD): ")
    payment_amount = input("Enter the payment amount: ")
    payment_method = input("Enter the payment method: ")
    payment_status = input("Enter the payment status: ")
    transaction_id = input("Enter the transaction id: ")

    cur.execute("""
        INSERT INTO payments
        (payment_id, order_id, payment_date, payment_amount,
         payment_method, payment_status, transaction_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING payment_id
    """, (payment_id, order_id, payment_date, payment_amount,
          payment_method, payment_status, transaction_id))

    result = cur.fetchall()
    conn.commit()
    print(f'Payment details are entered successfully: {result}')
    cur.close()


def fetch_payments():
    print("""
    1. All payments
    2. Pending payments
    3. Credit card payments
    """)
    choice = input("Enter your choice: ").strip()
    cur = conn.cursor()

    if choice == '1':
        cur.execute("SELECT * FROM payments")
    elif choice == '2':
        cur.execute("SELECT * FROM payments WHERE payment_status = 'Pending'")
    elif choice == '3':
        cur.execute("SELECT * FROM payments WHERE payment_method = 'Credit Card'")
    else:
        print("Invalid choice.")
        cur.close()
        return

    print_rows("Payment Details:", cur.fetchall())
    cur.close()


def update_payments():
    cur = conn.cursor()
    payment_id = int(input("Enter the payment ID: "))
    order_id = int(input("Enter the order ID: "))
    payment_date = input("Enter the payment date (YYYY-MM-DD): ")
    payment_amount = float(input("Enter the payment amount: "))
    payment_method = input("Enter the payment method: ")
    payment_status = input("Enter the payment status: ")
    transaction_id = input("Enter the transaction ID: ")

    cur.execute("""
        UPDATE payments
        SET order_id = %s,
            payment_date = %s,
            payment_amount = %s,
            payment_method = %s,
            payment_status = %s,
            transaction_id = %s
        WHERE payment_id = %s
        RETURNING payment_id
    """, (order_id, payment_date, payment_amount,
          payment_method, payment_status, transaction_id, payment_id))

    result = cur.fetchone()
    if result:
        conn.commit()
        print("Payment details updated successfully:", result[0])
    else:
        conn.rollback()
        print("Payment ID not found.")
    cur.close()


def delete_payments():
    cur = conn.cursor()
    payment_id = int(input("Enter the payment ID to delete: "))

    cur.execute("""
        DELETE FROM payments
        WHERE payment_id = %s
        RETURNING payment_id
    """, (payment_id,))

    result = cur.fetchone()
    if result:
        conn.commit()
        print("Payment deleted successfully:", result[0])
    else:
        conn.rollback()
        print("Payment ID not found.")
    cur.close()

def run_menu(title, actions):
    """Show a CRUD sub-menu. `actions` is a list of (label, function)."""
    while True:
        print(f"\n=========== {title} ===========")
        for number, (label, _) in enumerate(actions, start=1):
            print(f"{number}. {label}")
        print("0. Back to main menu")

        choice = input("Enter your choice: ").strip()

        if choice == '0':
            return
        if choice.isdigit() and 1 <= int(choice) <= len(actions):
            try:
                actions[int(choice) - 1][1]()
            except Exception as error:
                # Roll back so one failed query does not block later ones
                conn.rollback()
                print(f"Error: {error}")
        else:
            print("Invalid choice. Please try again.")


def crud_actions(name, create, fetch, update, delete):
    return [
        (f"Create {name}", create),
        (f"Fetch {name}", fetch),
        (f"Update {name}", update),
        (f"Delete {name}", delete),
    ]


def main():
    modules = {
        '1': ("Customers Management",
              crud_actions("Customer", create_customers, fetch_customers,
                           update_customers, delete_customers)),
        '2': ("Categories Management",
              crud_actions("Category", create_categories, fetch_categories,
                           update_categories, delete_categories)),
        '3': ("Orders Management",
              crud_actions("Order", create_orders, fetch_orders,
                           update_orders, delete_orders)),
        '4': ("Order Items Management",
              crud_actions("Order Item", create_order_items, fetch_order_items,
                           update_order_items, delete_order_items)),
        '5': ("Payments Management",
              crud_actions("Payment", create_payments, fetch_payments,
                           update_payments, delete_payments)),
    }

    try:
        while True:
            print("\n=========== ECOMATRIX MAIN MENU ===========")
            for key, (title, _) in modules.items():
                print(f"{key}. {title}")
            print("0. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == '0':
                print("Exited")
                break
            elif choice in modules:
                title, actions = modules[choice]
                run_menu(title, actions)
            else:
                print("Invalid choice. Please try again.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()