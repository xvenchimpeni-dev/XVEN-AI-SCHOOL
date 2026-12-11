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


