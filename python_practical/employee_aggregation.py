#Write a Python program using PyMongo to insert 6 documents into a collection 'employees' (name, department, salary). Then use the aggregation pipeline to display the department-wise average salary and the total number of employees, and use find() with a query to list employees earning more than 40000.


import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database and collection
db = client["company"]
collection = db["employees"]

# Insert 6 employee documents
employees = [
    {"name": "Vivek", "department": "IT", "salary": 50000},
    {"name": "Rahul", "department": "HR", "salary": 35000},
    {"name": "Amit", "department": "IT", "salary": 60000},
    {"name": "Priya", "department": "HR", "salary": 45000},
    {"name": "Sneha", "department": "Sales", "salary": 40000},
    {"name": "Rohan", "department": "Sales", "salary": 55000}
]

collection.insert_many(employees)
print("6 Employee Records Inserted Successfully!")

# Aggregation pipeline
pipeline = [
    {
        "$group": {
            "_id": "$department",
            "average_salary": {"$avg": "$salary"},
            "total_employees": {"$sum": 1}
        }
    }
]

print("\nDepartment-wise Salary Details:")

result = collection.aggregate(pipeline)

for record in result:
    print(record)

# Find employees earning more than 40000
print("\nEmployees Earning More Than 40000:")

records = collection.find({"salary": {"$gt": 40000}})

for emp in records:
    print(emp)

# Close connection
client.close()


