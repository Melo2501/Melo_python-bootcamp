student_scores = [98, 75, 100, 86, 100, 3]
total_scores = sum(student_scores)
number = len(student_scores)
# TODO: Print the average score
average_score = total_scores / number
print(average_score)

# TODO: Print the rankings, highest to lowest
print(sorted(student_scores, reverse=True))
print(sorted(student_scores, reverse=False))
