import pg8000.dbapi

conn = pg8000.dbapi.connect(
    host="localhost",
    port=5432,
    database="ecomatrix_db",
    user="postgres",
    password="SriniVas@234"
)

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
    """, (
        first_name,
        last_name,
        email,
        phone,
        address,
        city,
        state,
        pincode
    ))
        
    customers_id = cur.fetchone()
    conn.commit()

    print(f'Customer entered successfully: {customers_id}')

    cur.close()

create_customers()
conn.close()

def fetch_customers():
    cur = conn.cursor()

    cur.execute("SELECT * FROM customers ")
    cur.execute("SELECT * FROM customers where city = 'Visakhapatnam'")
    cur.execute("SELECT * FROM customers where email = 'vijay@gmail.com'")
    cur.execute("SELECT * FROM customers where city like 'V%'")
    cur.execute("select * from customers c join orders on  c .customer_id = orders.customer_id ;")

    customers = cur.fetchall()

    print("Customer Details:")

    for customer in customers:
        print(customer)


#fetch_customers()
#conn.close()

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
        print(f'customer with id {result[0]} updated successfully.')
    else:
        print(f'No customer found with id {customer_id}.')
#update_customers()
#conn.close()

def delete_customers():
    cur = conn.cursor()

    customer_id = input('Enter the customer id to delete:')
    cur.execute("""
        DELETE FROM customers
        WHERE customer_id = %s
        RETURNING customer_id
        """, (customer_id,))
    result = cur.fetchone()
    conn.commit()
    if result:
        print(f'customer with id {result[0]} deleted successfully.')
    else:
        print(f'No customer found with id {customer_id}.')
#delete_customers()
#conn.close()
while True:
    print("1. Create Customer")
    print("2. Fetch Customers")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        create_customers()
    elif choice == '2':
        fetch_customers()
    elif choice == '3':
        update_customers()
    elif choice == '4':
        delete_customers()
    elif choice == '5':
        break
    else:
        print("Invalid choice. Please try again.")

conn.close()



        



    
 

    
        