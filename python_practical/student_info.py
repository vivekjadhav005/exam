#Write a MongoDB program to create a collection named Student_info having fields: (Roll_No, Name, Course, Marks, City) Perform the following operations: i) Insert 5 student documents. ii) iii) iv) v) vi) vii) b) Find students having marks between 60 and 90. Update the city of the student named “Rahul”. Display top 3 students according to marks. Find the student having highest marks. Find all students from the “MCA” course. Sort students in descending order of marks.


from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

db = client["College"]
collection = db["Student_info"]

# i) Insert 5 student documents
students = [
    {"Roll_No": 1, "Name": "Rahul", "Course": "MCA", "Marks": 85, "City": "Pune"},
    {"Roll_No": 2, "Name": "Amit", "Course": "MBA", "Marks": 75, "City": "Mumbai"},
    {"Roll_No": 3, "Name": "Sneha", "Course": "MCA", "Marks": 92, "City": "Nashik"},
    {"Roll_No": 4, "Name": "Priya", "Course": "MCA", "Marks": 65, "City": "Nagpur"},
    {"Roll_No": 5, "Name": "Rohit", "Course": "MBA", "Marks": 55, "City": "Pune"}
]

collection.insert_many(students)
print("5 Student records inserted successfully")

# ii) Find students having marks between 60 and 90
print("\nStudents having marks between 60 and 90:")
for s in collection.find({"Marks": {"$gte": 60, "$lte": 90}}):
    print(s)

# iii) Update city of student named Rahul
collection.update_one(
    {"Name": "Rahul"},
    {"$set": {"City": "Mumbai"}}
)
print("\nRahul's city updated successfully")

# iv) Display top 3 students according to marks
print("\nTop 3 Students:")
for s in collection.find().sort("Marks", -1).limit(3):
    print(s)

# v) Find student having highest marks
print("\nStudent with Highest Marks:")
print(collection.find_one(sort=[("Marks", -1)]))

# vi) Find all students from MCA course
print("\nMCA Students:")
for s in collection.find({"Course": "MCA"}):
    print(s)

# vii) Sort students in descending order of marks
print("\nStudents in Descending Order of Marks:")
for s in collection.find().sort("Marks", -1):
    print(s)

    