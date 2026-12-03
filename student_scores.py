import json
from urllib.request import urlopen

import matplotlib.pyplot as plt


DATA_URL = "https://gist.githubusercontent.com/Sanjay10tech/d14779d6492d687d41512f76021e6812/raw/bd2c9d861c90f429f9aa015405d53944c83e735e/students.json"


def main():
    with urlopen(DATA_URL, timeout=30) as response:
        students = json.load(response)

    if not students:
        print("No student records found.")
        return

    names = []
    scores = []

    print("Student name | Test score")
    for student in students:
        name = student["name"]
        score = student["score"]
        names.append(name)
        scores.append(score)
        print(f"{name} | {score}")

    average = sum(scores) / len(scores)
    print(f"\nAverage score: {average:.2f}")

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(names, scores, color="steelblue")
    ax.bar_label(bars, padding=3)
    ax.axhline(average, color="darkorange", linestyle="--",
               label=f"Average: {average:.2f}")

    ax.set_title("Student Test Scores")
    ax.set_xlabel("Student")
    ax.set_ylabel("Test score")
    ax.set_ylim(0, max(scores) + 15)
    ax.legend()

    fig.tight_layout()
    fig.savefig("student_scores.png", dpi=150)
    print("Chart saved as student_scores.png")
    plt.show()


if __name__ == "__main__":
    main()