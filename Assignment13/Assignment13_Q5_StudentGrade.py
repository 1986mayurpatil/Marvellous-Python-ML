from Validation import AcceptNumber

def Grade(marks):
    if marks >= 75:
        return "Distinction"

    elif marks >= 60:
        return "First Class"

    elif marks >= 50:
        return "Second Class"

    else:
        return "Fail"

marks = AcceptNumber("Enter marks: ", decimal=True, marks=True)

ret = Grade(marks)

print("Grade:", ret)