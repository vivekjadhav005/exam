#Write a MongoDB program to create a collection named Product_info having fields: (Product_ID, Name, Category, Price, Quantity) Perform the following operations: i) Insert 5 product documents. ii) iii) iv) v) vi) vii) Find products whose price is between 500 and 5000. Update the price of the product named “Keyboard”. Delete all products whose quantity is 0. Display the product having lowest price. Find all products of the “Electronics” category. Sort products in ascending order of price.

from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["College"]
collection = db["Product_info"]

# i) Insert 5 product documents
products = [
    {"Product_ID": 1, "Name": "Keyboard", "Category": "Electronics", "Price": 800, "Quantity": 10},
    {"Product_ID": 2, "Name": "Mouse", "Category": "Electronics", "Price": 500, "Quantity": 15},
    {"Product_ID": 3, "Name": "Monitor", "Category": "Electronics", "Price": 4500, "Quantity": 5},
    {"Product_ID": 4, "Name": "Table", "Category": "Furniture", "Price": 3000, "Quantity": 0},
    {"Product_ID": 5, "Name": "Chair", "Category": "Furniture", "Price": 1500, "Quantity": 8}
]

collection.insert_many(products)
print("5 Products inserted successfully")

# ii) Find products whose price is between 500 and 5000
print("\nProducts with price between 500 and 5000:")
for p in collection.find({"Price": {"$gte": 500, "$lte": 5000}}):
    print(p)

# iii) Update price of Keyboard
collection.update_one(
    {"Name": "Keyboard"},
    {"$set": {"Price": 1000}}
)
print("\nKeyboard price updated successfully")

# iv) Delete products whose quantity is 0
collection.delete_many({"Quantity": 0})
print("\nProducts with quantity 0 deleted")

# v) Display product having lowest price
print("\nProduct with lowest price:")
print(collection.find_one(sort=[("Price", 1)]))

# vi) Find all products of Electronics category
print("\nElectronics Products:")
for p in collection.find({"Category": "Electronics"}):
    print(p)

# vii) Sort products in ascending order of price
print("\nProducts in ascending order of price:")
for p in collection.find().sort("Price", 1):
    print(p)


    