# Billing System (OOP-Based)

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class Bill:
    TAX_RATE = 0.18  # 18% GST

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def generate_bill(self):
        if not self.products:
            print("\nNo products added!")
            return

        print("\n================ BILL ================")
        print("{:<20}{:<10}{:<10}{:<12}".format(
            "Product", "Price", "Qty", "Total"))
        print("-" * 55)

        subtotal = 0

        for product in self.products:
            total = product.total_price()
            subtotal += total

            print("{:<20}₹{:<9.2f}{:<10}₹{:<10.2f}".format(
                product.name,
                product.price,
                product.quantity,
                total
            ))

        tax = subtotal * Bill.TAX_RATE
        final_total = subtotal + tax

        print("-" * 55)
        print(f"Subtotal : ₹{subtotal:.2f}")
        print(f"GST (18%): ₹{tax:.2f}")
        print(f"Final Bill: ₹{final_total:.2f}")
        print("=" * 55)


bill = Bill()

while True:
    print("\n========== Billing System ==========")
    print("1. Add Product")
    print("2. Generate Bill")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: ₹"))
        quantity = int(input("Enter Quantity: "))

        product = Product(name, price, quantity)
        bill.add_product(product)

        print("Product Added Successfully!")

    elif choice == "2":
        bill.generate_bill()

    elif choice == "3":
        print("Thank You for using Billing System!")
        break

    else:
        print("Invalid Choice! Please try again.")