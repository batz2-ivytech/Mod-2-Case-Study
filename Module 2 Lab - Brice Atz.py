#Brice Atz
#Honor Roll and Dean's List Program
#This program prompts the user to enter a student's first name, last name, and GPA. It then determines if the student has made the Dean's List or the Honor Roll

while True:
    last_name = input("Enter the student's last name (or 'ZZZ' to quit): ")

    if last_name == 'ZZZ':
        print("Quitting the program. Goodbye!")
        break
    
    first_name = input("Enter the student's first name: ")
    gpa = float(input("Enter the student's GPA: "))

    if gpa >= 3.5:
        print(f"Congratulations! {first_name} {last_name} has made the Dean's List.")
    elif gpa >= 3.25:
        print(f"Great job! {first_name} {last_name} has made the Honor Roll.")
    else:       
        print(f"{first_name} {last_name} did not make the Dean's List or the Honor Roll. Keep trying!")
