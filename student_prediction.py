
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score


# 1. Create Student Dataset

data = {
    'StudyHours': [
        1, 2, 3, 4, 5, 6, 7, 8, 2, 3,
        5, 6, 7, 8, 1, 4, 6, 9, 3, 7
    ],

    'Attendance': [
        40, 50, 55, 60, 65, 70, 75, 90, 45, 55,
        70, 80, 85, 95, 30, 65, 75, 98, 50, 90
    ],

    'PreviousMarks': [
        20, 30, 35, 40, 50, 55, 60, 85, 25, 35,
        55, 65, 70, 90, 15, 45, 60, 95, 30, 80
    ],

    'SleepHours': [
        5, 6, 6, 7, 7, 8, 7, 8, 5, 6,
        7, 8, 7, 8, 4, 6, 7, 9, 5, 8
    ],

    'Result': [
        0, 0, 0, 0, 1, 1, 1, 1, 0, 0,
        1, 1, 1, 1, 0, 0, 1, 1, 0, 1
    ]
}

df = pd.DataFrame(data)

print("STUDENT DATASET")
print(df)


# 2. Separate Input Features and Target

X = df.drop('Result', axis=1)
y = df['Result']


# 3. Split Dataset into Training and Testing

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)


# 4. Create and Train Decision Tree Model

model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)


# 5. Predict Test Results

y_pred = model.predict(X_test)

print("\nPREDICTED RESULTS")
print(y_pred)

print("\nACTUAL RESULTS")
print(y_test.values)


# 6. Calculate Model Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")


# 7. Predict a New Student Result

new_student = pd.DataFrame({
    'StudyHours': [7],
    'Attendance': [85],
    'PreviousMarks': [75],
    'SleepHours': [8]
})

prediction = model.predict(new_student)

print("\nNEW STUDENT PREDICTION")

if prediction[0] == 1:
    print("Student Result: PASS")
else:
    print("Student Result: FAIL")


# 8. Detect Overfitting and Underfitting

train_scores = []
test_scores = []

values = range(1, 11)

for i in values:

    model = DecisionTreeClassifier(
        max_depth=i,
        random_state=42
    )

    model.fit(X_train, y_train)

    # Training Accuracy
    train_pred = model.predict(X_train)

    train_acc = accuracy_score(
        y_train,
        train_pred
    )

    train_scores.append(train_acc)

    # Testing Accuracy
    test_pred = model.predict(X_test)

    test_acc = accuracy_score(
        y_test,
        test_pred
    )

    test_scores.append(test_acc)

    print(
        f"Depth: {i}, "
        f"Training Accuracy: {train_acc:.2f}, "
        f"Testing Accuracy: {test_acc:.2f}"
    )


# 9. Check List Lengths

print("\nCHECK GRAPH DATA")

print("Values:", len(values))
print("Training Scores:", len(train_scores))
print("Testing Scores:", len(test_scores))


# 10. Draw Accuracy Graph

plt.figure(figsize=(10, 6))

plt.plot(
    list(values),
    train_scores,
    marker='o',
    label='Training Accuracy'
)

plt.plot(
    list(values),
    test_scores,
    marker='o',
    label='Testing Accuracy'
)

plt.xlabel('Tree Max Depth')
plt.ylabel('Accuracy')

plt.title('Overfitting and Underfitting Detection')

plt.xticks(list(values))
plt.ylim(0, 1.05)

plt.legend()
plt.grid(True)

plt.show()

from sklearn.model_selection import GridSearchCV

param_grid = {
    'criterion' : ['gini', 'entropy'],
    'max_depth' : [2, 4, 6, 10, 20],
    'min_samples_split' : [5, 10, 20, 50, 100]
}

clf = GridSearchCV(
    DecisionTreeClassifier(),
    param_grid,
    cv=3,
    n_jobs=-1,
    scoring='accuracy'
)

clf.fit(X_train, y_train)

print('Show Best Parameters:', clf.best_params_)

clf.best_estimator_

print(accuracy_score(y_train, clf.best_estimator_.predict(X_train)))
print(accuracy_score(y_test, clf.best_estimator_.predict(X_test)))