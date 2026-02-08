
# SETS  ALMOST SAME WITH CURY BRACKET

# SETS

grades = [
    ("ALICE", "MATH", 85),
    ("BOB", "SCIENCE", 92),
    ("ALICE", "SCIENCE", 78),
    ("CHARLIE", "MATH", 88),
    ("ALICE", "ENGLISH", 95)
    ]

# Each tuple = (student_name, subject, grade)

students = {record[0] for record in grades}

print("Unique Students:")
print(students)
