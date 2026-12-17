#Write a Python program using PyMongo to perform CRUD operations on a collection 'products' (product_id, name, price, quantity): insert three products, update the price of one product, delete the product with the lowest quantity, and finally display all remaining products.

import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = client["shop"]
collection = db["products"]

# INSERT: Insert three products
products = [
    {"product_id": 101, "name": "Laptop", "price": 50000, "quantity": 10},
    {"product_id": 102, "name": "Mouse", "price": 500, "quantity": 5},
    {"product_id": 103, "name": "Keyboard", "price": 1500, "quantity": 2}
]

collection.insert_many(products)
print("3 Products Inserted Successfully!")

# UPDATE: Update price of Laptop
collection.update_one(
    {"product_id": 101},
    {"$set": {"price": 55000}}
)
print("Product Price Updated Successfully!")

# DELETE: Delete product with lowest quantity
lowest = collection.find_one(sort=[("quantity", 1)])

if lowest:
    collection.delete_one({"_id": lowest["_id"]})
    print("Product with Lowest Quantity Deleted:", lowest["name"])

# DISPLAY: Show remaining products
print("\nRemaining Products:")

for product in collection.find():
    print(product)

# Close connection
client.close()


