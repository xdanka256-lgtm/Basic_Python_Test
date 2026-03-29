
grades= []
while True:
    try:
        grade = int(input("Enter a grade: "))
        if grade == -999 and len(grades) < 10:
            print("Need at least 10 valid grades. Keep entering.")
        elif grade == -999:
            break
        elif 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Not in range, skip")
    except ValueError:
        print("Invalid input, skip")

print("Number of valid grades: ", len(grades))
print("The class average is: ", float(sum(grades)/len(grades)))
print("Highest grade: ", max(grades))
