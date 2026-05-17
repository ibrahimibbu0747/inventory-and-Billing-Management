import mysql.connector

# ─── Step 1: Connect to MySQL (no database selected yet) ───
def create_database():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="tiger"   # change this to your MySQL password
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS inventory_db")
    conn.close()
    print("Database created!")


# ─── Step 2: Helper function to connect with database ───
def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="tiger",   # change this
        database="inventory_db"
    )
    return conn


# ─── Step 3: Create all 4 tables ───
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Table 1: Products
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id    INT AUTO_INCREMENT PRIMARY KEY,
            product_name  VARCHAR(100) NOT NULL,
            category      VARCHAR(50),
            price         DECIMAL(10,2) NOT NULL,
            quantity      INT NOT NULL DEFAULT 0,
            supplier_name VARCHAR(100)
        )
    """)

    # Table 2: Customers
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id   INT AUTO_INCREMENT PRIMARY KEY,
            customer_name VARCHAR(100) NOT NULL,
            phone         VARCHAR(15),
            email         VARCHAR(100)
        )
    """)

    # Table 3: Sales (each bill)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id      INT AUTO_INCREMENT PRIMARY KEY,
            customer_id  INT,
            sale_date    DATETIME DEFAULT CURRENT_TIMESTAMP,
            total_amount DECIMAL(10,2),
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    # Table 4: Sale Items (products inside each bill)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sale_items (
            item_id    INT AUTO_INCREMENT PRIMARY KEY,
            sale_id    INT,
            product_id INT,
            quantity   INT,
            unit_price DECIMAL(10,2),
            FOREIGN KEY (sale_id)    REFERENCES sales(sale_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """)

    conn.commit()
    conn.close()
    print("All tables created successfully!")


# ─── Run when this file is executed directly ───
if __name__ == "__main__":
    create_database()
    create_tables()