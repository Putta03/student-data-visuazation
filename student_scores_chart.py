import requests
import matplotlib.pyplot as plt
from pathlib import Path

API_URL = "http://127.0.0.1:5000/api/students"

response = requests.get(API_URL, timeout=10)
response.raise_for_status()

students = response.json()

names = [student["name"] for student in students]
scores = [student["score"] for student in students]

average = sum(scores) / len(scores)

print("Student Scores:")
for student in students:
    print(student["name"], ":", student["score"])

print("Average Score:", round(average, 2))

plt.bar(names, scores)
plt.axhline(average, linestyle="--", label="Average")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")
plt.legend()
plt.tight_layout()

chart_path = Path.home() / "OneDrive" / "Desktop" / "student_scores_chart.png"
plt.savefig(chart_path, dpi=150)
print("Chart saved:", chart_path)

plt.show()
