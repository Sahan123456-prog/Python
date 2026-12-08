import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

data = {
    'StudyHours' : [1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 5, 6, 7, 8, 1, 4, 6, 9, 3, 7],

    'Attendance' : [40, 50, 55, 60, 65, 70, 75, 90, 45, 55,
                   70, 80, 85, 95, 30, 65, 75, 98, 50, 90],

    'PreviousMarks' : [20, 30, 35, 40, 50, 55, 60, 85, 25, 35,
                      55, 65, 70, 90, 15, 45, 60, 95, 30, 80],

    'SleepHours' : [5, 6, 6, 7, 7, 8, 7, 8, 5, 6,
                   7, 8, 7, 8, 4, 6, 7, 9, 5, 8],

    'Result' : [0, 0, 0, 0, 1, 1, 1, 1, 0, 0,
               1, 1, 1, 1, 0, 0, 1, 1, 0, 1]
}

df = pd.DataFrame(data)

print(df)

X = df.drop('Result', axis=1)

y = df['Result']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size = 0.3,
    random_state = 42
)

model = DecisionTreeClassifier(max_depth=3)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Predicted Results: ")
print(y_pred)

print("Actual Results: ")
print(y_test.values)

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy*100, "%")

new_student = pd.DataFrame({
    'StudyHours' : [7],
    'Attendance' : [85],
    'PreviousMarks' : [75],
    'SleepHours' : [8]
})

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("Student Result: PASS")
else:
    print("Student Result: FAIL") 