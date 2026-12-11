
# XVEN AI SCHOOL MAIN DASHBOARD

def main_menu():

    while True:
        print("\n==============================")
        print("       XVEN AI SCHOOL")
        print("==============================")
        print("1. Student Registration")
        print("2. Mathematics Lesson")
        print("3. English Lesson")
        print("4. Chichewa Lesson")
        print("5. Science Lesson")
        print("6. Examination")
        print("7. AI Teacher")
        print("8. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            print("Student Registration")
            print("Open registration module.")

        elif choice == "2":
            print("MATHEMATICS")
            print("Addition: 5 + 5 = 10")

        elif choice == "3":
            print("ENGLISH")
            print("A noun is a naming word.")

        elif choice == "4":
            print("CHICHEWA")
            print("Maina ndi mawu otchulira zinthu.")

        elif choice == "5":
            print("SCIENCE")
            print("Living things grow and reproduce.")

        elif choice == "6":
            print("Examination module coming soon.")

        elif choice == "7":
            print("XVEN AI TEACHER")
            print("Welcome! Ask your learning questions.")

        elif choice == "8":
            print("Thank you for using XVEN AI SCHOOL!")
            break

        else:
            print("Invalid choice. Try again.")

main_menu()
