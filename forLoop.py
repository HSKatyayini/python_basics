student_scores=[180,124,165,173,189,169,146]
print(sum(student_scores))
print(max(student_scores))

sum=0
for score in student_scores:
    sum=sum+score
print(sum)

max=student_scores[0]
for score in student_scores:
    if score>max:
        max=score
print(max)

