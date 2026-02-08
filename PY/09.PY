# STUDENT RECORDS  
# Just the 4 required exercises with clear comments

# 1. CREATE the dictionary with initial students
print("1. Creating student records...")
print("-" * 50)

student_records = {
    "student_001": {
        "name": "John",
        "age": 19,
        "major": "Computer Science",
        "grades": [85, 92, 78]
    },
    "student_002": {
        "name": "Sarah",
        "age": 20,
        "major": "Biology",
        "grades": [90, 88, 95]
    }
}

print("✓ Created records for John and Sarah\n")


# 2. ADD a new student (Mike)
print("2. Adding new student Mike...")
print("-" * 50)

student_records["student_003"] = {
    "name": "Mike",
    "age": 18,
    "major": "Math",
    "grades": [82, 79, 91]
}

print("✓ Mike added successfully\n")


# 3. UPDATE John's age to 20
print("3. Updating John's age...")
print("-" * 50)

student_records["student_001"]["age"] = 20

print("✓ John's age updated to 20\n")


# 4. LOOP through and print all students
print("4. All Student Information:")
print("=" * 50)

# Loop through each student
for student_id, student_info in student_records.items():
    # Get the name and major from student_info
    name = student_info["name"]
    major = student_info["major"]
    
    # Print in the requested format
    print(f"STUDENT ID: {student_id} | NAME: {name} | MAJOR: {major}")


# SIMPLE EXPLANATION:
# Dictionary is like a phonebook:
# - student_id is like the name you look up
# - student_info is like the phone number you find
# - We use ["key"] to access what we want from the dictionary