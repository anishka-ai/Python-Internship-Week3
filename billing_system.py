class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity


class BillingSystem:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"{product.name} added to cart successfully!")

    def calculate_bill(self):
        total = 0

        print("\n========== CUSTOMER BILL ==========")
        print(f"{'Product':<15}{'Price':<10}{'Qty':<8}{'Total'}")
        print("-" * 45)

        for product in self.products:
            amount = product.calculate_total()
            total += amount

            print(f"{product.name:<15}{product.price:<10.2f}"
                  f"{product.quantity:<8}{amount:.2f}")

        print("-" * 45)

        discount = 0

        if total >= 1000:
            discount = total * 0.10

        final_amount = total - discount

        print(f"\nSubtotal: Rs. {total:.2f}")
        print(f"Discount: Rs. {discount:.2f}")
        print(f"Final Amount: Rs. {final_amount:.2f}")
        print("===================================")
        print("Thank you for shopping!")


# Main Program
billing = BillingSystem()

product1 = Product("Notebook", 100, 5)
product2 = Product("Pen", 20, 10)
product3 = Product("Bag", 800, 1)

billing.add_product(product1)
billing.add_product(product2)
billing.add_product(product3)

billing.calculate_bill()