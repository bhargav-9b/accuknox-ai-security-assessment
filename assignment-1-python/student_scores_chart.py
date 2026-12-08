
import requests
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:8000/students"


def fetch_student_scores():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    return response.json()


def calculate_average(students):
    if not students:
        return 0

    total = sum(student["score"] for student in students)
    return total / len(students)


def display_results(students, average):
    print("\nSTUDENT TEST SCORES")
    print("-" * 35)

    for student in students:
        print(f"{student['name']}: {student['score']}")

    print("-" * 35)
    print(f"Average Score: {average:.2f}")


def create_bar_chart(students):
    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    plt.bar(names, scores)

    plt.title("Student Test Scores")
    plt.xlabel("Students")
    plt.ylabel("Marks")

    plt.ylim(0, 100)
    plt.tight_layout()

    plt.savefig("student_scores.png")
    print("\nBar chart saved as student_scores.png")

    plt.show()


def main():
    try:
        students = fetch_student_scores()

        average = calculate_average(students)

        display_results(students, average)

        create_bar_chart(students)

    except requests.RequestException as error:
        print("API Error:", error)

    except (KeyError, TypeError, ValueError) as error:
        print("Invalid student data:", error)


if __name__ == "__main__":
    main()
