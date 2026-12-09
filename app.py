
# Food Ordering System - Monolithic Architecture

users = {}
cart = {}
orders = {}

restaurants = {
    1: "Pizza Hut",
    2: "KFC",
    3: "Dominos"
}

menu = {
    1: {"Pizza": 250, "Pasta": 150},
    2: {"Burger": 120, "Fried Chicken": 200},
    3: {"Cheese Pizza": 300, "Garlic Bread": 100}
}

current_user = None

while True:
    print("\n===== FOOD ORDERING SYSTEM =====")
    print("1. User Accounts")
    print("2. Restaurant Listing")
    print("3. Food Menu")
    print("4. Shopping Cart")
    print("5. Order Placement")
    print("6. Online Payment")
    print("7. Order Tracking")
    print("8. Delivery Management")
    print("9. Exit")

    choice = input("Enter choice: ")

    # 1. User Accounts
    if choice == "1":
        print("1. Register  2. Login  3. Profile")
        option = input("Enter option: ")

        if option == "1":
            name = input("Username: ")
            password = input("Password: ")

            if name in users:
                print("Username already exists")
            else:
                users[name] = password
                print("Registration successful")

        elif option == "2":
            name = input("Username: ")
            password = input("Password: ")

            if name in users and users[name] == password:
                current_user = name
                cart.setdefault(name, {})
                print("Login successful")
            else:
                print("Invalid credentials")

        elif option == "3":
            print("Current user:", current_user)

    # 2. Restaurant Listing
    elif choice == "2":
        search = input("Search restaurant (Enter for all): ")

        for rid, name in restaurants.items():
            if search.lower() in name.lower():
                print(rid, name)

    # 3. Food Menu
    elif choice == "3":
        for rid, name in restaurants.items():
            print(rid, name)

        rid = int(input("Restaurant ID: "))

        if rid in menu:
            for item, price in menu[rid].items():
                print(item, "- Rs.", price)
        else:
            print("Invalid restaurant")

    # 4. Shopping Cart
    elif choice == "4":
        if current_user is None:
            print("Please login first")
            continue

        basket = cart[current_user]

        print("1. Add  2. Remove  3. Update  4. View")
        option = input("Enter option: ")

        if option == "1":
            rid = int(input("Restaurant ID: "))

            if rid not in menu:
                print("Invalid restaurant")
                continue

            for item, price in menu[rid].items():
                print(item, price)

            item = input("Food name: ")

            if item in menu[rid]:
                qty = int(input("Quantity: "))

                if qty > 0:
                    if item in basket:
                        basket[item]["qty"] += qty
                    else:
                        basket[item] = {
                            "price": menu[rid][item],
                            "qty": qty
                        }

                    print("Item added to cart")

        elif option == "2":
            item = input("Food name: ")
            basket.pop(item, None)
            print("Cart updated")

        elif option == "3":
            item = input("Food name: ")

            if item in basket:
                qty = int(input("New quantity: "))

                if qty > 0:
                    basket[item]["qty"] = qty
                else:
                    basket.pop(item)

        elif option == "4":
            total = 0

            for item, data in basket.items():
                amount = data["price"] * data["qty"]
                total += amount
                print(item, data["qty"], "Rs.", amount)

            print("Total: Rs.", total)

    # 5. Order Placement
    elif choice == "5":
        if current_user is None:
            print("Please login first")
            continue

        basket = cart[current_user]

        if not basket:
            print("Cart is empty")
            continue

        address = input("Delivery address: ")

        total = sum(
            data["price"] * data["qty"]
            for data in basket.values()
        )

        print("Total: Rs.", total)
        confirm = input("Confirm order (yes/no): ")

        if confirm.lower() == "yes":
            oid = len(orders) + 1

            orders[oid] = {
                "user": current_user,
                "items": basket.copy(),
                "address": address,
                "total": total,
                "payment": "Pending",
                "status": "Received",
                "partner": "Not assigned"
            }

            basket.clear()
            print("Order placed successfully")
            print("Order ID:", oid)

    # 6. Online Payment
    elif choice == "6":
        oid = int(input("Order ID: "))

        if oid in orders and current_user is not None:
            order = orders[oid]

            if order["user"] != current_user:
                print("Access denied")
                continue

            if order["payment"] == "Paid":
                print("Already paid")
                continue

            print("Amount: Rs.", order["total"])
            print("1. UPI  2. Card  3. Net Banking")

            method = input("Payment method: ")

            if method in ["1", "2", "3"]:
                order["payment"] = "Paid"
                print("Demo payment successful")
            else:
                print("Invalid payment method")
        else:
            print("Invalid order or login required")

    # 7. Order Tracking
    elif choice == "7":
        oid = int(input("Order ID: "))

        if oid in orders and current_user is not None:
            order = orders[oid]

            if order["user"] == current_user:
                print("Order ID:", oid)
                print("Status:", order["status"])
                print("Payment:", order["payment"])
                print("Delivery Partner:", order["partner"])
            else:
                print("Access denied")
        else:
            print("Invalid order or login required")

    # 8. Delivery Management
    elif choice == "8":
        oid = int(input("Order ID: "))

        if oid in orders:
            order = orders[oid]

            if order["payment"] != "Paid":
                print("Payment pending")
                continue

            partner = input("Delivery partner name: ")
            order["partner"] = partner

            print("1. Received")
            print("2. Preparing")
            print("3. Picked Up")
            print("4. Delivered")

            status = input("Update status: ")

            statuses = {
                "1": "Received",
                "2": "Preparing",
                "3": "Picked Up",
                "4": "Delivered"
            }

            if status in statuses:
                order["status"] = statuses[status]
                print("Delivery updated successfully")
        else:
            print("Order not found")

    elif choice == "9":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
