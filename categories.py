import pg8000.dbapi

conn = pg8000.dbapi.connect(
    host="localhost",
    port=5432,
    database="ecomatrix_db",
    user="postgres",
    password="SriniVas@234"
)
def create_categories():
    cur= conn.cursor()
    category_id = input('Enter the category id:')
    category_name = input('Enter the category name:')
    description = input('Enter the description:')
    category_status = input('Enter the category status:')
    image_url = input('Enter the image url:')
    cur.execute("""
        INSERT INTO categories
        (category_id,category_name,description,category_status,image_url)
        values (%s,%s,%s,%s,%s)
        returning category_id
        """, 
        (category_id, category_name, description, category_status,image_url))
    category_id = cur.fetchall()
    conn.commit()
    print(f'category datails are entered:{category_id}')
#create_categories()
#conn.close()
def fetch_categories():
    curr = conn.cursor()
    curr.execute("select * from categories ")
    categories = curr.fetchall()
    print("Categories Details:")
    for category in categories:
        print(category)
    curr.close()
#fetch_categories()
#conn.close()

def update_categories():
    cur = conn.cursor()
    category_id = input('Enter the category id to update:')
    category_name = input('Enter the new category name:')
    description = input('Enter the new description:')
    category_status = input('Enter the new category status:')
    image_url = input('Enter the new image url:')
    cur.execute("""
        UPDATE categories
        SET category_name = %s,
            description = %s,
            category_status = %s,
            image_url = %s
        WHERE category_id = %s
    """, (category_name, description, category_status, image_url, category_id))
    conn.commit()
    print("Category details updated successfully.")
#update_categories()
#conn.close()

def delete_categories():
    cur = conn.cursor()
    category_id = input('Enter the category id to delete:')
    cur.execute("""DELETE FROM categories where category_id = %s
                returning category_id""",
                (category_id,))
    delete_categories = cur.fetchall()
    conn.commit()
    print(f'category details are deleted:{delete_categories}')
#delete_categories()
#conn.close()
while True:
    print("""=========================== Categories Management ============================
    1. Create Category
    2.Fetch Categories
    3.Update Category
    4.Delete Category
    5.Exit
    """)
    choice = input("Enter your choice:")

    if choice == '1':
        create_categories()
    elif choice == '2':
        fetch_categories()
    elif choice == '3':
        update_categories()
    elif choice == '4':
        delete_categories()
    elif choice == '5':
        print("Exited")
        conn.close()
        break
    else:
        print("Invalid choice. Please try again.")
