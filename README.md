# AccuKnox AI Security Engineer Trainee Assessment

## Assignment 1 – Python Programming

### Task 1: Books API and SQLite
- Fetches book information from the Open Library REST API.
- Stores book titles, authors and publication years in SQLite.
- Displays the stored records.

### Task 2: Student Scores and Bar Chart
- Fetches student scores from a locally hosted HTTP API.
- Calculates the average score.
- Generates and saves a bar chart as student_scores.png.

### Task 3: CSV to SQLite
- Reads user names and email addresses from users.csv.
- Inserts records into a local SQLite database.
- Displays the stored user records.

## Technologies Used
- Python
- REST API
- SQLite
- Requests
- Matplotlib
- CSV

## How to Run

Install dependencies:

```bash
pip install requests matplotlib
### Run Task 1
python books_api_sqlite.py

### Run Task 2
First terminal:
python student_api.py

Second terminal:
python student_scores_chart.py

### Run Task 3
python csv_to_sqlite.py
