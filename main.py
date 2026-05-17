from database  import create_database, create_tables
import inventory
import billing


# ─── Inventory sub-menu ───
def inventory_menu():
    while True:
        print("\n========== INVENTORY MANAGEMENT ==========")
        print("1. Add Product")
        print("2. View All Products")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. Search Product")
        print("6. Low Stock Alert")
        print("7. Back to Main Menu")
        print("===========================================")

        choice = input("Enter choice: ")

        if   choice == "1": inventory.add_product()
        elif choice == "2": inventory.view_all_products()
        elif choice == "3": inventory.update_product()
        elif choice == "4": inventory.delete_product()
        elif choice == "5": inventory.search_product()
        elif choice == "6": inventory.check_low_stock()
        elif choice == "7": break
        else: print("Invalid choice! Try again.")


# ─── Billing sub-menu ───
def billing_menu():
    while True:
        print("\n============= BILLING & SALES =============")
        print("1. Create New Bill")
        print("2. Add New Customer")
        print("3. View All Customers")
        print("4. View Sales Report")
        print("5. Back to Main Menu")
        print("===========================================")

        choice = input("Enter choice: ")

        if   choice == "1": billing.create_bill()
        elif choice == "2": billing.add_customer()
        elif choice == "3": billing.view_customers()
        elif choice == "4": billing.view_sales_report()
        elif choice == "5": break
        else: print("Invalid choice! Try again.")


# ─── Main entry point ───
def main():
    print("Initializing database...")
    create_database()   # creates DB if not exists
    create_tables()     # creates tables if not exists

    while True:
        print("\n" + "="*45)
        print("      INVENTORY & BILLING SYSTEM")
        print("         Smart Shop — Bangalore")
        print("="*45)
        print("1. Inventory Management")
        print("2. Billing & Sales")
        print("3. Exit")
        print("="*45)

        choice = input("Enter choice: ")

        if   choice == "1": inventory_menu()
        elif choice == "2": billing_menu()
        elif choice == "3":
            print("\nThank you! Goodbye.")
            break
        else:
            print("Invalid choice!")


# Only runs when this file is executed directly
if __name__ == "__main__":
    main()