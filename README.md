# XVEN-AI-SCHOOL
XVEN AI Offline Primary School Learning System


# XVEN AI SCHOOL - LEARNING MENU

def learning_menu():
    print("\n===== XVEN AI SCHOOL =====")
    print("1. Mathematics")
    print("2. English")
    print("3. Chichewa")
    print("4. Science")
    print("5. Social Studies")
    print("6. Exit")

    choice = input("Choose your subject: ")

    if choice == "1":
        print("MATHEMATICS")
        print("Lesson: Addition")
        print("Example: 5 + 3 = 8")

    elif choice == "2":
        print("ENGLISH")
        print("Lesson: Nouns")
        print("A noun is a naming word.")

    elif choice == "3":
        print("CHICHEWA")
        print("Lesson: Maina")
        print("Dzina ndi mawu otchulira munthu kapena chinthu.")

    elif choice == "4":
        print("SCIENCE")
        print("Lesson: Living things")
        print("Living things grow and reproduce.")

    elif choice == "5":
        print("SOCIAL STUDIES")
        print("Lesson: Community")
        print("A community is a group of people living together.")

    elif choice == "6":
        print("Thank you for learning!")

    else:
        print("Invalid choice. Try again.")

learning_menu()


# XVEN AI AUTOMATIC EXAMINATION

def start_exam():
    questions = [
        {
            "question": "What is 5 + 5?",
            "answer": "10"
        },
        {
            "question": "What is 10 x 2?",
            "answer": "20"
        },
        {
            "question": "What is 20 - 5?",
            "answer": "15"
        }
    ]

    score = 0

    print("\n=== XVEN AI EXAMINATION ===")

    for number, item in enumerate(questions, 1):
        print("\nQuestion", number)
        print(item["question"])

        answer = input("Your answer: ")

        if answer.strip().lower() == item["answer"].lower():
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            print("Correct answer:", item["answer"])

    print("\n=== EXAM RESULTS ===")
    print("Your score:", score, "/", len(questions))

    percentage = (score / len(questions)) * 100

    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Grade: A")
    elif percentage >= 60:
        print("Grade: B")
    elif percentage >= 40:
        print("Grade: C")
    else:
        print("Grade: Needs improvement")


start_exam()



# XVEN AI TEACHER

def xven_teacher():
    print("\n===== XVEN AI TEACHER =====")
    print("Ask me about your lessons.")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nStudent: ").lower().strip()

        if question == "exit":
            print("XVEN AI: Goodbye. Keep learning!")
            break

        elif "what is a noun" in question:
            print("XVEN AI: A noun is a naming word.")

        elif "what is addition" in question:
            print("XVEN AI: Addition means putting numbers together.")

        elif "what is science" in question:
            print("XVEN AI: Science is the study of the natural world.")

        elif "what is community" in question:
            print("XVEN AI: A community is a group of people living together.")

        elif "moni" in question:
            print("XVEN AI: Moni! Takulandirani ku XVEN AI SCHOOL.")

        elif "chiyani" in question:
            print("XVEN AI: Chonde funsani funso lanu momveka bwino.")

        else:
            print("XVEN AI: I don't know this answer yet.")
            print("Please study your lesson or ask another question.")

xven_teacher()


# XVEN AI STUDENT REGISTRATION

import json
import os

FILE = "students.json"

def register_student():
    name = input("Enter student name: ")
    standard = input("Enter standard: ")
    age = input("Enter age: ")

    students = []

    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            students = json.load(file)

    student = {
        "name": name,
        "standard": standard,
        "age": age
    }

    students.append(student)

    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)

    print("Registration successful!")
    print("Welcome to XVEN AI SCHOOL,", name)


def show_students():
    if not os.path.exists(FILE):
        print("No students registered yet.")
        return

    with open(FILE, "r") as file:
        students = json.load(file)

    print("\n=== REGISTERED STUDENTS ===")

    for student in students:
        print("Name:", student["name"])
        print("Standard:", student["standard"])
        print("Age:", student["age"])
        print("--------------------")


print("1. Register student")
print("2. View students")

choice = input("Choose: ")

if choice == "1":
    register_student()
elif choice == "2":
    show_students()
else:
    print("Invalid choice.")


package com.xven.aischool

import android.app.Activity
import android.os.Bundle
import android.widget.TextView
import android.widget.LinearLayout
import android.view.Gravity

class MainActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val layout = LinearLayout(this)
        layout.orientation = LinearLayout.VERTICAL
        layout.gravity = Gravity.CENTER
        layout.setPadding(24, 24, 24, 24)

        val title = TextView(this)
        title.text = "XVEN AI SCHOOL"
        title.textSize = 28f
        title.gravity = Gravity.CENTER

        val welcome = TextView(this)
        welcome.text = "Learn Anywhere. Learn Offline."
        welcome.textSize = 18f
        welcome.gravity = Gravity.CENTER

        layout.addView(title)
        layout.addView(welcome)

        setContentView(layout)
    }
}



