
def display_menu():
    print("Student Record Menu")
    print("1 - Add Student Record")
    print("2 - View Saved Records")
    print("3 - Exit")

def add_student_record():
    name = input("Enter student name: ")
    grade = input("Enter student grade: ")
    try:
        with open("students.txt", "a") as file:
            file.write(f"{name},{grade}\n")
        print("Record saved successfully.")
    except Exception as e:
        print("Error saving record:", e)

def view_saved_records():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()
            if records:
                print("\n Saved Records")
                for record in records:
                    print(record.strip())
            else:
                print("No records found yet.")
    except FileNotFoundError:
        print("No records found yet.")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student_record()
        elif choice == "2":
            view_saved_records()
        elif choice == "3":
            print("Exiting program!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
