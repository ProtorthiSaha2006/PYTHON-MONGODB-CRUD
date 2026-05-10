from pymongo import MongoClient
import sys

# --- DATABASE CONNECTION ---
try:
    # We add a 2-second timeout so the program doesn't hang forever if MongoDB is off
    client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000)
    
    # This line triggers a connection attempt immediately to check if the server is live
    client.server_info() 
    
    db = client["newdb"]
    products = db["products"]
    print("Connected to MongoDB successfully!")

except Exception as e:
    print("--- ERROR ---")
    print("Could not connect to MongoDB. Please ensure the MongoDB service is running.")
    print(f"Details: {e}")
    sys.exit() # Stops the program if the database isn't found

# --- FUNCTIONS ---

def insert_record():
    try:
        pid = int(input("Enter product id: "))
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        data = {"ProdId": pid, "Name": name, "Price": price}
        products.insert_one(data)
        print("Record inserted successfully")
    except ValueError:
        print("Invalid input! ID must be an integer and Price must be a number.")

def display_records():
    print("\n--- All Product Records ---")
    all_docs = list(products.find())
    if not all_docs:
        print("No records found in the database.")
    for record in all_docs:
        print(record)

def search_record():
    try:
        pid = int(input("Enter product id to search: "))
        result = products.find_one({"ProdId": pid})
        if result:
            print("Record found:", result)
        else:
            print("Record not found.")
    except ValueError:
        print("Invalid input! Product ID must be a number.")

def update_record():
    try:
        pid = int(input("Enter product id to update: "))
        new_price = float(input("Enter new price: "))
        result = products.update_one(
            {"ProdId": pid},
            {"$set": {"Price": new_price}}
        )
        if result.modified_count > 0:
            print("Record updated successfully")
        else:
            print("Record not found or price is the same.")
    except ValueError:
        print("Invalid input!")

def delete_record():
    try:
        pid = int(input("Enter product ID to delete: "))
        result = products.delete_one({"ProdId": pid})
        if result.deleted_count > 0:
            print("Record deleted successfully")
        else:
            print("Record not found")
    except ValueError:
        print("Invalid input!")

def sorted_records():
    choice = input("Enter 'a' for ascending and 'd' for descending: ").lower()
    if choice == 'a':
        direction = 1
        print("\nProducts sorted by price (Ascending):")
    elif choice == 'd':
        direction = -1
        print("\nProducts sorted by price (Descending):")
    else:
        print("Invalid choice")
        return

    for record in products.find().sort("Price", direction):
        print(record)

# --- MAIN MENU ---

while True:
    print("\n---- PRODUCT MANAGEMENT SYSTEM ----")
    print("1. Insert Record")
    print("2. Display Records")
    print("3. Search Record")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Sort Records")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            insert_record()
        elif choice == 2:
            display_records()
        elif choice == 3:
            search_record()
        elif choice == 4:
            update_record()
        elif choice == 5:
            delete_record()
        elif choice == 6:
            sorted_records()
        elif choice == 7:
            print("Program ended. Goodbye!")
            break
        else:
            print("Please select a number between 1 and 7.")
    except ValueError:
        print("Invalid input! Please enter a number.")