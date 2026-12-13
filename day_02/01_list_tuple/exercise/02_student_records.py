student_names = ("Juan", "Maria", "Joseph")
student_scores = (70, 90, 81)

# TODO: Print the student scores and names in the following format
"""
Student Records:
    Student: Juan scored 70 in the exam.
    Student: Maria scored 90 in the exam.
    Student: Joseph scored 81 in the exam.
"""
for student_name, student_score in zip (student_names, student_scores):
    print(f"Student: {student_name} scored {student_score} in the exam.")

# Challenge: Print the highest scorer
highest_score = max(student_scores)
highest_score_index = student_scores.index(highest_score)
if highest_score == 90:
    print(f"{highest_score_index} is the highest scorer.")