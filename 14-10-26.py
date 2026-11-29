class Product:
    def __init__(self,product_id,name,price,quantity,category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
    def display_product(self):
        print(f"product_id:{self.product_id}")
        print(f"name:{self.name}")
        print(f"price:{self.price}")
        print(f"quantity:{self.quantity}")
        print(f"category:{self.category}")
    def add_to_cart(self, purchase_quantity):
        self.purchase_quantity = purchase_quantity
        if self.purchase_quantity <= 0:
         print("Please enter a valid purchase quantity.")
        elif self.purchase_quantity > self.quantity:
         print("Insufficient stock available.")
        else:
         self.quantity -= purchase_quantity
         print("Product added to cart successfully.")
    def calculate_total(self,purchase_quantity):
      total_price = self.price * purchase_quantity
      return total_price
    def apply_discount(self, total_amount):
     if total_amount >= 5000:
        return total_amount * 0.10
     elif total_amount >= 2000:
        return total_amount * 0.05
     else:
        return 0
    def generate_bill(self, purchase_quantity):
        result = self.add_to_cart(purchase_quantity)

        if result == False:
           return

        total_amount = self.calculate_total(purchase_quantity)
        discount = self.apply_discount(total_amount)
        final_amount = total_amount - discount

        print(f"\nProduct Name: {self.name}")
        print(f"Purchase Quantity: {purchase_quantity}")
        print(f"Total Amount: ₹{total_amount:.2f}")
        print(f"Discount Amount: ₹{discount:.2f}")
        print(f"Final Payable Amount: ₹{final_amount:.2f}")
        print(f"\nRemaining Stock: {self.quantity}")
Product1 = Product(101, "Wireless Headphones", 2500, 20, "Electronics")

Product1.display_product()
print()
Product1.generate_bill(2)