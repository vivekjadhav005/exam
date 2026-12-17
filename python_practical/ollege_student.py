#Write a Python program using PyMongo to connect to MongoDB, create a database 'college' and a collection ‘student’, and insert 5 documents containing roll_no, name, course and marks. Then display all students whose marks are greater than 60, sorted by marks in descending order.
import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Create database
db = client["college"]

# Create collection
collection = db["student"]

# Insert 5 student documents
students = [
    {"roll_no": 1, "name": "Vivek", "course": "MCA", "marks": 85},
    {"roll_no": 2, "name": "Rahul", "course": "MCA", "marks": 55},
    {"roll_no": 3, "name": "Amit", "course": "MBA", "marks": 75},
    {"roll_no": 4, "name": "Priya", "course": "MCA", "marks": 90},
    {"roll_no": 5, "name": "Sneha", "course": "MBA", "marks": 60}
]

collection.insert_many(students)

print("5 Student Records Inserted Successfully!")

# Display students whose marks are greater than 60
print("\nStudents with marks greater than 60:")

records = collection.find(
    {"marks": {"$gt": 60}}
).sort("marks", -1)

for student in records:
    print(student)

client.close()


