import pymysql as py

user = ""
passwd = ""


# adds trailing spaces to match the given column width
def pad(val, width):
    s = str(val)
    spaces = width - len(s)
    if spaces > 0:
        return s + (" " * spaces)
    return s

#=========================== Pymysql Connection Function ===========================

def get_connection(use_db=True):
    if use_db:
        return py.connect(host="localhost", user=user, password=passwd, database="3d_print")
    return py.connect(host="localhost", user=user, password=passwd)


def change_credentials():
    global user, passwd
    old = user, passwd
    user = input("Enter new MySQL username: ")
    passwd = input("Enter new MySQL password: ")
    try:
        q = get_connection()
        q.close()
        print("Credentials updated successfully.")
    except Exception as e:
        print("Connection failed with new credentials, keeping old credentials:", e)
        user, passwd = old


#=========================== Database and Table Creation ===========================
def setup():
    q = get_connection(use_db=False)
    cur = q.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS 3d_print")
    cur.execute("USE 3d_print")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS filament (
            fid INT PRIMARY KEY,
            fcolor VARCHAR(50),
            ftype VARCHAR(50),
            favailable FLOAT,
            fbrand VARCHAR(50)
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            rid INT PRIMARY KEY,
            cname VARCHAR(100),
            item VARCHAR(100),
            fid INT,
            filused FLOAT,
            cost FLOAT,
            FOREIGN KEY (fid) REFERENCES filament(fid) ON DELETE SET NULL
        )
    """)
    q.commit()

    choice = input("Do you want to add sample data? (y/n): ").strip().lower()
    if choice == "y":
        sample_filaments = [
            (1, "Black", "PLA", 1000.0, "eSUN"),
            (2, "White", "PETG", 850.0, "Hatchbox"),
            (3, "Red", "PLA", 500.0, "Sunlu")
        ]
        sample_receipts = [
            (101, "Aarav", "Phone Stand", 1, 50.0, 250.0),
            (102, "Meera", "Keychain Set", 2, 30.0, 150.0)
        ]
        for row in sample_filaments:
            cur.execute("INSERT IGNORE INTO filament VALUES (%s, %s, %s, %s, %s)", row)
        for row in sample_receipts:
            cur.execute("INSERT IGNORE INTO receipts VALUES (%s, %s, %s, %s, %s, %s)", row)
        q.commit()
        print("Sample data added.")
    q.close()


#=========================== Filament Table Functions ===========================

def show_filaments():
    q = get_connection()
    cur = q.cursor()
    cur.execute("SELECT * FROM filament")
    rows = cur.fetchall()
    if not rows:
        print("\nNo filaments found.")
    else:
        print()
        print(pad("FID", 6), pad("Color", 12), pad("Type", 10), pad("Amount(g)", 12), pad("Brand", 15))
        print("-" * 58)
        for row in rows:
            print(pad(row[0], 6), pad(row[1], 12), pad(row[2], 10), pad(row[3], 12), pad(row[4], 15))
    q.close()


def add_filament():
    fid = int(input("Enter Filament ID: "))
    fcolor = input("Enter Filament Color: ")
    ftype = input("Enter Filament Type (e.g., PLA, PETG, ABS): ")
    favailable = float(input("Enter Filament Available (in grams): "))
    fbrand = input("Enter Filament Brand: ")

    q = get_connection()
    cur = q.cursor()
    cur.execute(
        "INSERT INTO filament VALUES (%s, %s, %s, %s, %s)",
        (fid, fcolor, ftype, favailable, fbrand)
    )
    q.commit()
    q.close()
    print("Filament added successfully.")


def update_filament_amount():
    fid = int(input("Enter Filament ID to update: "))
    new_amount = float(input("Enter new Filament Amount (in grams): "))

    q = get_connection()
    cur = q.cursor()
    cur.execute("UPDATE filament SET favailable = %s WHERE fid = %s", (new_amount, fid))
    q.commit()
    if cur.rowcount == 0:
        print("Filament ID not found.")
    else:
        print("Amount of filament available updated successfully.")
    q.close()


def remove_filament():
    fid = int(input("Enter Filament ID to remove: "))

    q = get_connection()
    cur = q.cursor()
    cur.execute("DELETE FROM filament WHERE fid = %s", (fid,))
    q.commit()
    if cur.rowcount == 0:
        print("Filament ID not found.")
    else:
        print("Filament removed successfully.")
    q.close()


#=========================== Customer Receipt Table Functions ===========================

def show_receipts():
    q = get_connection()
    cur = q.cursor()
    cur.execute("SELECT * FROM receipts")
    rows = cur.fetchall()
    if not rows:
        print("\nNo receipts found.")
    else:
        print()
        print(pad("RID", 6), pad("Customer", 15), pad("Item", 18), pad("FID", 6), pad("Used(g)", 10), pad("Cost", 10))
        print("-" * 70)
        for row in rows:
            fid_display = str(row[3]) if row[3] is not None else "N/A"
            print(pad(row[0], 6), pad(row[1], 15), pad(row[2], 18), pad(fid_display, 6), pad(row[4], 10), pad(row[5], 10))
    q.close()


def add_receipt():
    rid = int(input("Enter Receipt ID: "))
    cname = input("Enter Customer Name: ")
    item = input("Enter Item Printed: ")

    show_filaments()
    fid = int(input("\nEnter Filament ID used: "))
    f_used = float(input("Enter Filament Amount Used (in grams): "))
    cost = float(input("Enter Cost: "))

    q = get_connection()
    cur = q.cursor()
    cur.execute("SELECT favailable FROM filament WHERE fid = %s", (fid,))
    result = cur.fetchone()

    if result is None:
        print("Invalid Filament ID.")

    elif f_used > result[0]:
        print("Not enough filament available.")

    else:
        cur.execute("INSERT INTO receipts VALUES (%s, %s, %s, %s, %s, %s)", (rid, cname, item, fid, f_used, cost))
        cur.execute("UPDATE filament SET favailable = favailable - %s WHERE fid = %s", (f_used, fid)) #updates filament available in filament table accordingly 
        q.commit()
        print("Receipt added and filament amount updated.")
    q.close()


def search_receipt():
    key = input("Enter Receipt ID or Customer Name to search: ").strip()
    q = get_connection()
    cur = q.cursor()
    if key.isdigit():
        cur.execute("SELECT * FROM receipts WHERE rid = %s", (int(key),))
    else:
        cur.execute("SELECT * FROM receipts WHERE cname LIKE %s", ("%" + key + "%",))
    rows = cur.fetchall()
    if not rows:
        print("No matching receipts found.")
    else:
        print()
        print(pad("RID", 6), pad("Customer", 15), pad("Item", 18), pad("FID", 6), pad("Used(g)", 10), pad("Cost", 10))
        print("-" * 70)
        for row in rows:
            fid_display = str(row[3]) if row[3] is not None else "N/A"
            print(pad(row[0], 6), pad(row[1], 15), pad(row[2], 18), pad(fid_display, 6), pad(row[4], 10), pad(row[5], 10))
    q.close()


def delete_receipt():
    rid = int(input("Enter Receipt ID to delete: "))

    q = get_connection()
    cur = q.cursor()
    cur.execute("DELETE FROM receipts WHERE rid = %s", (rid,))
    q.commit()
    if cur.rowcount == 0:
        print("Receipt ID not found.")
    else:
        print("Receipt deleted successfully.")
    q.close()


#=========================== Menu Functions ===========================

def filament_menu():
    while True:
        print("\n--- Filament Table Menu ---")
        print("0. Back to Previous Menu")
        print("1. Show all Filaments")
        print("2. Add New Filament")
        print("3. Update Filament Amount")
        print("4. Remove Filament")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            break
        elif choice == "1":
            show_filaments()
        elif choice == "2":
            add_filament()
        elif choice == "3":
            update_filament_amount()
        elif choice == "4":
            remove_filament()
        else:
            print("Invalid choice.")


def customer_menu():
    while True:
        print("\n--- Customer Receipts Menu ---")
        print("0. Back to Previous Menu")
        print("1. Show all Customer Receipts")
        print("2. Add Receipt")
        print("3. Search Receipt")
        print("4. Delete Receipt")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            break
        elif choice == "1":
            show_receipts()
        elif choice == "2":
            add_receipt()
        elif choice == "3":
            search_receipt()
        elif choice == "4":
            delete_receipt()
        else:
            print("Invalid choice.")


def main_menu():
    while True:
        print("\n=== 3D Print Management System ===")
        print("0. Exit Program")
        print("1. Filament Table")
        print("2. Customer Receipts Table")
        print("3. Change User and Password")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Exiting program.")
            break
        elif choice == "1":
            filament_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            change_credentials()
        else:
            print("Invalid choice.")



user = input("Enter MySQL username: ")
passwd = input("Enter MySQL password: ")
setup()
main_menu()
