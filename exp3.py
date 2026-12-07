
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler

# ---------------- LOAD DATASET ----------------

df = pd.read_csv('dataset.csv')

print(df.head())

# ---------------- PREPROCESSING ----------------

# Separate input and output
x = df.drop('Loan_Status', axis=1)
y = df['Loan_Status']

# Encode categorical features
x = pd.get_dummies(x, drop_first=True, dtype=int)

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# ---------------- RANDOM FOREST ----------------

model = RandomForestClassifier(n_estimators=100, random_state=42)

model.fit(x_train, y_train)

model_pred = model.predict(x_test)

rf_accuracy = accuracy_score(y_test, model_pred)

print("\nRandom Forest Accuracy:", rf_accuracy)

# Random Forest Confusion Matrix
rf_cm = confusion_matrix(y_test, model_pred)

print("\nRandom Forest Confusion Matrix:")
print(rf_cm)

# Random Forest Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(rf_cm, annot=True, cmap='Blues', fmt='d')
plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# ---------------- SVM ----------------

# Feature Scaling
scaler = StandardScaler()

x_scaled_train = scaler.fit_transform(x_train)
x_scaled_test = scaler.transform(x_test)

# Model creation
svm = SVC()

# Training
svm.fit(x_scaled_train, y_train)

# Prediction
svm_pred = svm.predict(x_scaled_test)

svm_accuracy = accuracy_score(y_test, svm_pred)

print("\nSVM Accuracy:", svm_accuracy)

# SVM Confusion Matrix
svm_cm = confusion_matrix(y_test, svm_pred)

print("\nSVM Confusion Matrix:")
print(svm_cm)

# SVM Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(svm_cm, annot=True, cmap='Greens', fmt='d')
plt.title("SVM Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# ---------------- ACCURACY COMPARISON ----------------

models = ['Random Forest', 'SVM']
accuracies = [rf_accuracy, svm_accuracy]

plt.figure(figsize=(7, 5))
plt.bar(models, accuracies)
plt.title("Random Forest vs SVM Accuracy")
plt.xlabel("Models")
plt.ylabel("Accuracy")
plt.ylim(0, 1)
plt.show()
