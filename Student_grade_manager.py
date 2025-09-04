student_scores=input("Enter the student score sepearted by commas:")
scores=[int(score) for score in student_scores.split(",")]

grades=[
    "A" if score>=90 else
    "B" if score>=80 else
    "C" if score>=70 else
    "D" if score>=60 else
    "F"
    for score in scores
]

passing_students=[score for score in scores if score>=60]
failing_students=[score for score in scores if score<60]

print("\n-------Student grades----")
for i,(score,grade) in enumerate(zip(scores,grades),start=1):
         print(f"student{i}:Score={score},Grade={grade}")
print("\n--------- Passing and failing student--------------")
print("passing_students:",passing_students)
print("Failing_student:",failing_students)
 
