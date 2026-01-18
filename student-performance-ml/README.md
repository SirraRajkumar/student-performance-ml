Student Marks Prediction Using Linear Regression
Project Overview

This project predicts a student’s final exam score (G3) using their first and second period scores (G1, G2).
The goal is to understand how previous academic performance influences final results using a simple machine learning model.

📊 Dataset

Source: Kaggle – Student Performance Dataset

Link: https://www.kaggle.com/datasets/ineubytes/student-performance

The dataset contains students’ academic scores and educational details.

Exploratory Data Analysis (EDA)

Checked dataset structure, data types, and missing values

No missing values were found in the selected features

Analyzed distributions of exam scores

Observed strong positive correlation between:

G1 and G3

G2 and G3

Scatter plots showed a near-linear relationship, justifying the use of Linear Regression

Data Preprocessing

Selected features:

G1 – First period grade

G2 – Second period grade

Target variable:

G3 – Final grade

Split the dataset into:

80% training data

20% testing data

Model Used

Linear Regression (Scikit-learn)

Trained on training data to learn the relationship between G1, G2, and G3

Model Evaluation

Evaluation metric: Mean Squared Error (MSE)

Obtained MSE ≈ 4.2

This means the model’s predictions are, on average, about 2 marks away from the actual final score

Conclusion

Previous exam scores (G1, G2) are strong predictors of final performance

Linear Regression works well as a baseline model for this dataset

The project demonstrates a complete ML workflow:

EDA → preprocessing → training → evaluation