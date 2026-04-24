# student record management system

# function to calculate total
def calculate_total(s1, s2, s3):
    return s1 + s2 + s3

# function to calculate average 
def calculte_average(total):
    return total /3

while True:
    # ==== INPUT ====
    name = input("enter student name: ")
    student_id= int(input("Enter student ID: "))

    s1 = int(input ("Enter score 1: "))
    s2 = int( input("Enter score 2: "))
    s3 = int(input("Enter score 3: "))


    # ==== PROCESSING ====
    total = calculate_total(s1, s2, s3,)
    average = calculte_average(total)

    # Decision (Grade)
    if average >= 70:
      grade = 'A'
    elif average >= 60:
      grade = 'B'
    elif average >= 50:
      grade = 'C'
    else: 
      grade = 'F'

    # ==== OUTPUT ====
    print("\n--- Student Record ---")
    print("Name:", name)
    print("Student ID:", student_id)
    print("Total Score:", total)
    print("Average Score:", average)
    print("Grade:", grade)

    choose = input("Do you want to Enter for another student (yes/no)")
    if choose != "yes":
       print("Program ended")
       break