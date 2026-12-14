# Student Mark Prediction using Machine Learning

## Project Overview
Student Mark Prediction is a simple Machine Learning project that predicts students' marks based on the number of hours they study.

This project uses **Linear Regression**, a supervised machine learning algorithm, to understand the relationship between study hours and student marks.

## Technologies Used
- Python
- NumPy
- Matplotlib
- Scikit-learn

## Algorithm Used
**Linear Regression**

Linear Regression predicts the relationship between an independent variable (study hours) and a dependent variable (student marks).

## Project Structure

```text
student_mark_prediction(ML)/
│
├── dataset.py
├── student_mark_prediction.png
└── README.md
```

## Dataset

Sample dataset used in this project:

| Study Hours | Student Marks |
|---|---|
| 1 | 35 |
| 2 | 40 |
| 3 | 50 |
| 4 | 55 |
| 5 | 65 |

## Installation

Install the required Python libraries:

```bash
pip install numpy matplotlib scikit-learn
```

## How to Run

1. Clone or download this project.
2. Open the project folder in VS Code.
3. Install the required libraries.
4. Run the Python file:

```bash
python dataset.py
```

5. View the regression graph.
6. The graph will be saved as `student_mark_prediction.png`.

## Output

The project generates a regression graph containing:

- Blue dots – Actual student marks.
- Red line – Predicted regression line.

## Learning Outcomes

- Understanding Machine Learning basics.
- Learning supervised learning.
- Understanding Linear Regression.
- Training a machine learning model using `fit()`.
- Predicting values using `predict()`.
- Visualizing results using Matplotlib.

## Future Improvements

- Use a larger student dataset.
- Calculate model accuracy.
- Predict marks for new study hours.
- Build a simple web application using Flask or Streamlit.

## Author

Developed as a beginner Machine Learning project using Python.
