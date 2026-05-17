from database import get_connection
from datetime import datetime


# ─── Add new customer and return their ID ───
def add_customer():
    print("\n--- ADD CUSTOMER ---")
    name  = input("Enter Customer Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email (press Enter to skip): ")

    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO customers (customer_name, phone, email)
        VALUES (%s, %s, %s)
    """, (name, phone, email))
    conn.commit()
    cid = cursor.lastrowid   # get the auto-generated ID
    conn.close()
    print(f"Customer added! Customer ID: {cid}")
    return cid


# ─── View all customers ───
def view_customers():
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers")
    rows   = cursor.fetchall()
    conn.close()

    print("\n--- CUSTOMER LIST ---")
    print(f"{'ID':<5} {'Name':<20} {'Phone':<15} {'Email'}")
    print("-"*55)
    for c in rows:
        print(f"{c[0]:<5} {c[1]:<20} {c[2]:<15} {c[3]}")


# ─── Create a new bill (core feature) ───
def create_bill():
    print("\n--- CREATE NEW BILL ---")
    print("1. Existing Customer\n2. New Customer")
    choice = input("Choose: ")

    if choice == "1":
        view_customers()
        cid = int(input("Enter Customer ID: "))
    else:
        cid = add_customer()

    # Fetch customer name for bill printout
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT customer_name, phone FROM customers WHERE customer_id=%s", (cid,)
    )
    customer = cursor.fetchone()
    conn.close()

    # Create a new sale record (total=0 for now, updated later)
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO sales (customer_id, total_amount) VALUES (%s, 0)", (cid,)
    )
    conn.commit()
    sale_id = cursor.lastrowid
    conn.close()

    items = []   # list to store items for bill printout
    total = 0

    while True:
        # Show available products
        conn   = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT product_id, product_name, price, quantity FROM products WHERE quantity > 0"
        )
        products = cursor.fetchall()
        conn.close()

        print("\n--- AVAILABLE PRODUCTS ---")
        print(f"{'ID':<5} {'Name':<20} {'Price':>8} {'Stock':>7}")
        print("-"*42)
        for p in products:
            print(f"{p[0]:<5} {p[1]:<20} {p[2]:>8.2f} {p[3]:>7}")

        pid = int(input("\nEnter Product ID (0 to finish bill): "))
        if pid == 0:
            break

        product = next((p for p in products if p[0] == pid), None)
        if not product:
            print("Product not found!")
            continue

        qty = int(input(f"Quantity (available: {product[3]}): "))
        if qty > product[3]:
            print("Insufficient stock!")
            continue

        subtotal = qty * product[2]
        total   += subtotal
        items.append((product[1], qty, product[2], subtotal))

        # Insert into sale_items and reduce stock
        conn   = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO sale_items (sale_id, product_id, quantity, unit_price)
            VALUES (%s, %s, %s, %s)
        """, (sale_id, pid, qty, product[2]))
        cursor.execute(
            "UPDATE products SET quantity = quantity - %s WHERE product_id = %s",
            (qty, pid)
        )
        conn.commit()
        conn.close()
        print(f"Added: {product[1]} x {qty} = ₹{subtotal:.2f}")

    # Update final total in sales table
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE sales SET total_amount=%s WHERE sale_id=%s", (total, sale_id)
    )
    conn.commit()
    conn.close()

    print_bill(sale_id, customer, items, total)


# ─── Print formatted bill on terminal ───
def print_bill(sale_id, customer, items, total):
    print("\n" + "="*50)
    print("        INVENTORY & BILLING SYSTEM")
    print("          Smart Shop — Bangalore")
    print("="*50)
    print(f"Bill No   : #{sale_id}")
    print(f"Date/Time : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
    print(f"Customer  : {customer[0]}")
    print(f"Phone     : {customer[1]}")
    print("-"*50)
    print(f"{'Item':<20} {'Qty':>5} {'Rate':>8} {'Amount':>10}")
    print("-"*50)
    for item in items:
        print(f"{item[0]:<20} {item[1]:>5} {item[2]:>8.2f} {item[3]:>10.2f}")
    print("-"*50)
    print(f"{'TOTAL AMOUNT':>36}  ₹{total:>8.2f}")
    print("="*50)
    print("      Thank you for shopping with us!")
    print("="*50)


# ─── Sales report using JOIN ───
def view_sales_report():
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT s.sale_id, c.customer_name, s.sale_date, s.total_amount
        FROM   sales s
        JOIN   customers c ON s.customer_id = c.customer_id
        ORDER  BY s.sale_date DESC
    """)
    sales = cursor.fetchall()
    conn.close()

    print("\n--- SALES REPORT ---")
    print(f"{'Bill#':<8} {'Customer':<20} {'Date':<22} {'Amount':>10}")
    print("-"*62)
    grand_total = 0
    for s in sales:
        print(f"{s[0]:<8} {s[1]:<20} {str(s[2]):<22} ₹{s[3]:>8.2f}")
        grand_total += s[3]
    print("-"*62)
    print(f"{'GRAND TOTAL':>52} ₹{grand_total:>8.2f}")