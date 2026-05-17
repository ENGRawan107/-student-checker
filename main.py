from grading import is_valid_score, classify_score, get_advice
from report_writer import build_report, save_report

try:
    number_of_students = int(input("How many students? "))

    excellent_count = 0
    passed_count = 0
    failed_count = 0

    for i in range(number_of_students):

        student_name = input("Enter student name: ").strip()

        if student_name == "":
            print("Student name cannot be empty.")

        else:
            score = float(input("Enter student score from 0 to 100: "))

            if not is_valid_score(score):
                print("Score must be between 0 and 100.")

            else:
                status = classify_score(score)
                advice = get_advice(score)

                if status == "Excellent":
                    excellent_count += 1
                elif status == "Passed":
                    passed_count += 1
                else:
                    failed_count += 1

                report = build_report(student_name, score, status, advice)

                filename = save_report(student_name, report)

                print(report)
                print(f"Report saved to: {filename}")

    print("\nFinal Summary")
    print("--------------------")
    print(f"Total Students: {number_of_students}")
    print(f"Excellent Students: {excellent_count}")
    print(f"Passed Students: {passed_count}")
    print(f"Failed Students: {failed_count}")

except ValueError:
    print("Invalid input. Please enter numbers only.")