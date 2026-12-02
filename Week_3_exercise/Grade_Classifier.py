# Grade Classifier

def grade_classifier():

    scores = input("Enter student scores separated by spaces: ")

    scores = [float(score) for score in scores.split()]

    for score in scores:

        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"

        print("Score:", format(score, ".1f"), "Grade:", grade)


grade_classifier()
