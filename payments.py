import psycopg
from psycopg.rows import dict_row

conn = psycopg.connect(
    host="localhost",
    port=5432,
    database="ecomatrix_db",
    user="postgres",
    password="SriniVas@234"
)
def create_payments():
    cur = conn.cursor()
    payment_id = input("Enter the Payment id:")
    order_id  = input(" Enter the Order id :")
    payment_date = input("Enter the Payment date :")
    payment_amount = input("Enter the payment amount : ")
    payment_method = input("Enter then payment  Method: ")
    payment_status = input("Enter the Payment status :")
    transaction_id = input("Enter the transcation id : ")
    cur.execute("""
    INSERT INTO payments
    ( payment_id,order_id ,payment_date, payment_amount, payment_method, payment_status,transaction_id)
    Values (%s,%s,%s,%s,%s,%s,%s)
    RETURNING Payment_id
    """,(payment_id,order_id,payment_date,payment_amount,payment_method,payment_status,transaction_id))
    payment_id = cur.fetchall()
    conn.commit()
    print(f'payment details are entered Sucessfully:{order_id}')
#create_payments()
#conn.close()

def fetch_payments():
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM payments
        WHERE payment_status = 'Pending'
    """)
    cur.execute(""" SELECT * 
    FROM payments 
    WHERE payment_method = 'Credit Card'
    """)
    payments = cur.fetchall()
    for payment in payments:
        print(payment)
    cur.close()
#fetch_payments()
#conn.close()

def update_payments():
    cur = conn.cursor()

    payment_id = int(input("Enter the Payment ID: "))
    order_id = int(input("Enter the Order ID: "))
    payment_date = input("Enter the Payment Date (YYYY-MM-DD): ")
    payment_amount = float(input("Enter the Payment Amount: "))
    payment_method = input("Enter the Payment Method: ")
    payment_status = input("Enter the Payment Status: ")
    transaction_id = input("Enter the Transaction ID: ")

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
#update_payments()

def delete_payments():
    cur = conn.cursor()

    payment_id = int(input("Enter the Payment ID to delete: "))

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


delete_payments()

