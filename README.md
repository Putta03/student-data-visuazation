# Student Data Visualization

A lightweight Python project that serves student test scores through a local Flask REST API and visualizes the results using Matplotlib.

## Project Structure

- **`app.py`** — Flask backend exposing student score data via JSON endpoints.
- **`student_scores_chart.py`** — Client script that fetches scores from the API, calculates the class average, prints a summary to the console, and generates a bar chart saved to your Desktop.

## Prerequisites

- Python 3.8 or higher
- `flask`
- `requests`
- `matplotlib`

Install the required packages:

```bash
pip install flask requests matplotlib
```

## How to Run

### 1. Start the Flask API Server

In your first terminal, run:

```bash
python app.py
```

The API will start at `http://127.0.0.1:5000`:
- `GET /` — Health check message (`Welcome to Student Scores API`)
- `GET /api/students` — Returns a JSON array of student names and test scores

### 2. Generate the Visualization

While the Flask server is running, open a second terminal and run:

```bash
python student_scores_chart.py
```

This script will:
1. Fetch the student scores from `http://127.0.0.1:5000/api/students`.
2. Print each student's score and the overall average score in the terminal.
3. Display a bar chart with a dashed average line and save a high-resolution PNG (`student_scores_chart.png`) to `~/OneDrive/Desktop/`.
