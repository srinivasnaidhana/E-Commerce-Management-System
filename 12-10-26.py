import json

products = []

while True:
    product = {}

    product["product_code"] = input("Enter Product Code: ")
    product["product_name"] = input("Enter Product Name: ")
    product["brand"] = input("Enter Brand Name: ")
    product["price"] = float(input("Enter Product Price: "))
    product["warranty_years"] = int(input("Enter Warranty Period (years): "))

    products.append(product)

    choice = input("Do you want to add another product? (yes/no): ").lower()

    if choice != "yes":
        break

with open("products.json", "w") as file:
    json.dump(products, file, indent=4)

print("Product details saved successfully to products.json")




