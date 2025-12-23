# Grading System Rules:
# - 90-100: A (Excellent)
# - 80-89: B (Very Good)
# - 70-79: C (Good)
# - 60-69: D (Satisfactory)
# - 0-59: F (Fail)
# - Invalid: Marks outside 0-100 range

def gradef(marks) :
    if marks >= 90 and marks <= 100:
        grade = "A"
    elif marks < 90 and marks >= 80:
        grade = "B"
    elif marks < 80 and marks >= 70:
        grade = "C"
    elif marks < 70 and marks >= 60:
        grade = "D"
    elif marks < 60 :
        grade = "F"
    else :
        return "Invalid Input"

    return grade

def main():
    name = input("Enter student name: ")
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            grade = gradef(marks)
            if grade != "Invalid Input":
                break
            else:
                print("Invalid marks. Please enter marks between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a valid integer for marks.")
    print(f'Result For {name}:')
    print(f'Marks : {marks}/100')
    print(f'Grade : {grade}')
    if grade=="A":
        print("Besttt...")
    elif grade=="B":
        print("Very Good! Keep it up! ")
    elif grade=="C":
        print("Not bad! must improve...")
    elif grade=="D":
        print("Bad! Need to improve...")
    elif grade=="F":
        print("Better Luck! Next time...")


if __name__ == "__main__":
    main()