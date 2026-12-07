
import requests
import matplotlib.pyplot as plt



url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url, timeout=30)
response.raise_for_status()

students = response.json()

print("Total students:", len(students))



student_names = []
math_scores = []

for student in students:
    name = student["first_name"] + " " + student["last_name"]
    score = student["math_score"]

    student_names.append(name)
    math_scores.append(score)




total_score = sum(math_scores)
average_score = total_score / len(math_scores)

print("Total math score:", total_score)
print("Average math score:", round(average_score, 2))





plt.figure(figsize=(12, 6))

plt.bar(student_names[:20], math_scores[:20])

plt.xlabel("Student Names")
plt.ylabel("Math Scores")
plt.title("Math Scores of First 20 Students")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()


plt.savefig("student_scores_chart.png")


plt.show()

print("Chart saved successfully!")
