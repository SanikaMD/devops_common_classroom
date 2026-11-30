# -------------------------------
# ONLINE SHOPPING CART SYSTEM
# -------------------------------

# Dictionary (Product Name : Price)
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Headphone": 1500,
    "Pen Drive": 800
}

# List (Shopping Cart)
cart = []

# Set (Unique Categories Purchased)
categories = set()#no duplicate values  

while True:

    print("\n========== ONLINE SHOPPING ==========")
    print("1. View Products")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # -----------------------
    # View Products
    # -----------------------
    if choice == "1":

        print("\nAvailable Products")

        for product, price in products.items():
            print(product, "=", "₹", price)

    # -----------------------
    # Add Product
    # -----------------------
    elif choice == "2":

        item = input("Enter Product Name: ").title()

        if item in products:

            quantity = int(input("Enter Quantity: "))

            # Tuple
            cart_item = (item, quantity, products[item])

            cart.append(cart_item)

            # Set
            categories.add(item)

            print(item, "Added Successfully")

        else:
            print("Product Not Available")

    # -----------------------
    # Remove Product
    # -----------------------
    elif choice == "3":

        item = input("Enter Product Name to Remove: ").title()

        found = False

        for product in cart:

            if product[0] == item:
                cart.remove(product)
                found = True
                print(item, "Removed Successfully")
                break

        if not found:
            print("Item Not Found")

    # -----------------------
    # View Cart
    # -----------------------
    elif choice == "4":

        if len(cart) == 0:
            print("Cart is Empty")

        else:

            total = 0

            print("\nYour Cart")

            print("--------------------------------------------")
            print("Product\tQty\tPrice\tSubtotal")
            print("--------------------------------------------")

            for item in cart:

                subtotal = item[1] * item[2]
                total += subtotal

                print(item[0], "\t", item[1], "\t₹", item[2], "\t₹", subtotal)

            print("--------------------------------------------")
            print("Total =", total)

    # -----------------------
    # Checkout
    # -----------------------
    elif choice == "5":

        if len(cart) == 0:
            print("Cart is Empty")

        else:

            total = 0

            for item in cart:
                total += item[1] * item[2]

            print("\nOriginal Total = ₹", total)

            # Operators + if else
            if total >= 50000:
                discount = total * 0.15

            elif total >= 20000:
                discount = total * 0.10

            elif total >= 5000:
                discount = total * 0.05

            else:
                discount = 0

            total_after_discount = total - discount

            gst = total_after_discount * 0.18

            final_bill = total_after_discount + gst

            print("Discount = ₹", discount)
            print("GST (18%) = ₹", gst)
            print("Final Bill = ₹", final_bill)

            print("\nProducts Purchased")
            print(categories)

    # -----------------------
    # Exit
    # -----------------------
    elif choice == "6":

        print("Thank You For Shopping")
        break

    else:
        print("Invalid Choice")
