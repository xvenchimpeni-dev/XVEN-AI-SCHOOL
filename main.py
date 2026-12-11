
# XVEN AI SCHOOL SYSTEM
# Version 1.0

school_name = "XVEN AI SCHOOL"

print("=" * 35)
print(school_name)
print("Welcome to your learning system!")
print("=" * 35)

student_name = input("Enter your name: ")

print("Welcome,", student_name)
print("Let's start learning!")

subjects = [
    "Mathematics",
    "English",
    "Chichewa",
    "Science",
    "Social Studies",
    "Agriculture",
    "Computer Studies"
]

print("\nAvailable subjects:")

for number, subject in enumerate(subjects, start=1):
    print(number, subject)
  
