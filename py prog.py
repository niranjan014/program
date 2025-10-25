catalog = []  # list to store product dictionaries

def add_product():

name = input("Enter product name: ")

price = float(input("Enter product price: "))

stock = int(input("Enter stock quantity: "))

product = {

    "id": len(catalog) + 1,

    "name": name,

    "price": price,

    "stock": stock

}

catalog.append(product)

print("✅ Product added successfully!")

def view_products():

"""Display all products"""

if not catalog:

    print("No products available.")

    return

print("\n📦 Product Catalog:")

for p in catalog:

    print(f"ID: {p['id']} | Name: {p['name']} | Price: ₹{p['price']} | Stock: {p['stock']}")

def search_product():

"""Find a product by ID"""

pid = int(input("Enter product ID to search: "))

for p in catalog:

    if p["id"] == pid:

        print(f"\n🔍 Product Found:\nName: {p['name']}\nPrice: ₹{p['price']}\nStock: {p['stock']}")

        return

print("❌ Product not found.")

def update_product():

"""Update an existing product"""

pid = int(input("Enter product ID to update: "))

for p in catalog:

    if p["id"] == pid:

        print(f"Current Name: {p['name']}")

        p["name"] = input("Enter new name: ") or p["name"]

        p["price"] = float(input("Enter new price: ") or p["price"])

        p["stock"] = int(input("Enter new stock: ") or p["stock"])

        print("✅ Product updated successfully!")

        return

print("❌ Product not found.")

def delete_product():

"""Delete a product by ID"""

pid = int(input("Enter product ID to delete: "))

for p in catalog:

    if p["id"] == pid:

        catalog.remove(p)

        print("🗑️ Product deleted successfully!")

        return

print("❌ Product not found.")

def main():

"""Main menu"""

while True:

    print("\n==== PRODUCT CATALOG MENU ====")

    print("1. Add Product")

    print("2. View All Products")

    print("3. Search Product")

    print("4. Update Product")

    print("5. Delete Product")

    print("6. Exit")



    choice = input("Enter your choice: ")



    if choice == "1":

        add_product()

    elif choice == "2":

        view_products()

    elif choice == "3":

        search_product()

    elif choice == "4":

        update_product()

    elif choice == "5":

        delete_product()

    elif choice == "6":

        print("👋 Exiting program.")

        break

    else:

        print("⚠️ Invalid choice, try again.")

if name == "main":

main()