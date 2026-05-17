from database import get_connection


# ─── Add a new product ───
def add_product():
    print("\n--- ADD PRODUCT ---")
    name     = input("Enter Product Name: ")
    category = input("Enter Category: ")
    price    = float(input("Enter Price (₹): "))
    quantity = int(input("Enter Quantity: "))
    supplier = input("Enter Supplier Name: ")

    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (product_name, category, price, quantity, supplier_name)
        VALUES (%s, %s, %s, %s, %s)
    """, (name, category, price, quantity, supplier))
    conn.commit()
    conn.close()
    print(f"\nProduct '{name}' added successfully!")


# ─── View all products in a table format ───
def view_all_products():
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    conn.close()

    if not products:
        print("\nNo products found.")
        return

    print("\n" + "="*75)
    print(f"{'ID':<5} {'Name':<20} {'Category':<15} {'Price':>8} {'Stock':>7} {'Supplier'}")
    print("="*75)
    for p in products:
        print(f"{p[0]:<5} {p[1]:<20} {p[2]:<15} {p[3]:>8.2f} {p[4]:>7} {p[5]}")
    print("="*75)


# ─── Update product price, quantity or supplier ───
def update_product():
    view_all_products()
    pid = int(input("\nEnter Product ID to update: "))

    print("What to update?\n1. Price\n2. Quantity\n3. Supplier")
    choice = input("Choice: ")

    conn   = get_connection()
    cursor = conn.cursor()

    if choice == "1":
        val = float(input("New Price: "))
        cursor.execute("UPDATE products SET price=%s WHERE product_id=%s", (val, pid))
    elif choice == "2":
        val = int(input("New Quantity: "))
        cursor.execute("UPDATE products SET quantity=%s WHERE product_id=%s", (val, pid))
    elif choice == "3":
        val = input("New Supplier: ")
        cursor.execute("UPDATE products SET supplier_name=%s WHERE product_id=%s", (val, pid))

    conn.commit()
    conn.close()
    print("Product updated successfully!")


# ─── Delete a product ───
def delete_product():
    view_all_products()
    pid     = int(input("\nEnter Product ID to delete: "))
    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":
        conn   = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE product_id=%s", (pid,))
        conn.commit()
        conn.close()
        print("Product deleted!")


# ─── Search product by name ───
def search_product():
    keyword = input("Enter product name to search: ")
    conn    = get_connection()
    cursor  = conn.cursor()
    cursor.execute(
        "SELECT * FROM products WHERE product_name LIKE %s",
        (f"%{keyword}%",)
    )
    results = cursor.fetchall()
    conn.close()

    if results:
        for p in results:
            print(f"ID:{p[0]} | {p[1]} | {p[2]} | ₹{p[3]} | Stock:{p[4]}")
    else:
        print("No product found.")


# ─── Alert for low stock products ───
def check_low_stock():
    threshold = int(input("Enter low stock threshold (e.g. 10): "))
    conn      = get_connection()
    cursor    = conn.cursor()
    cursor.execute(
        "SELECT product_name, quantity FROM products WHERE quantity < %s",
        (threshold,)
    )
    items = cursor.fetchall()
    conn.close()

    if not items:
        print("\nAll products are sufficiently stocked.")
    else:
        print(f"\nLOW STOCK ALERT (below {threshold} units):")
        for item in items:
            print(f"  - {item[0]}: {item[1]} units remaining")