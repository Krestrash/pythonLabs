import numpy as np

np.random.seed(15)

students = np.array([f"Студент {i+1}" for i in range(20)])
subjects = np.array(["Матанализ", "Программирование", "Оптика", "Базы данных", "Английский"])

grades = np.random.randint(4, 11, size=(20, 5))

student_avg = np.round(grades.mean(axis=1), 2)
subject_avg = np.round(grades.mean(axis=0), 2)

best_score = student_avg.max()
worst_score = student_avg.min()

best_students = students[student_avg == best_score]
worst_students = students[student_avg == worst_score]

easiest_subj = subjects[subject_avg.argmax()]
hardest_subj = subjects[subject_avg.argmin()]

fund = 100000
no_failing_grades = np.all(grades >= 6, axis=1)

scholarships = np.zeros(len(students))
if np.any(no_failing_grades):
    fund_shares = student_avg * no_failing_grades
    scholarships = np.round((fund_shares / fund_shares.sum()) * fund, 2)

print("Ведомость успеваемости:")
for i in range(len(students)):
    print(f"{students[i]:<11} | Оценки: {grades[i]} | Ср. балл: {student_avg[i]:<4} | Стипендия: {scholarships[i]} \n")

print("Результаты")
print(f"Лучший результат ({best_score}): {', '.join(best_students)}")
print(f"Худший результат ({worst_score}): {', '.join(worst_students)}")

print("\nСредний балл по предметам:")
for subj, avg in zip(subjects, subject_avg):
    print(f"{subj}: {avg}")

print(f"\nСамый простой предмет: {easiest_subj} ({subject_avg.max()})")
print(f"Самый сложный предмет: {hardest_subj} ({subject_avg.min()})\n")

print(f"Стипендиальный фонд {fund}  получили {np.sum(no_failing_grades)} чел без оценок ниже 6")