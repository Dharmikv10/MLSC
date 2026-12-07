import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler
import seaborn as sns

df=pd.read_csv('student_placement.csv')
x=df.drop('Placed', axis=1)
y=df['Placed']
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)
model=LogisticRegression(max_iter=1000)
model.fit(x_train_scaled, y_train)
y_pred=model.predict(x_test_scaled)
print("Accuracy Score: ", accuracy_score(y_test, y_pred))
print("Confusion Matrix: \n", confusion_matrix(y_test, y_pred))
print("Classification Report: \n", classification_report(y_test, y_pred))

plt.scatter(x['CGPA'], x['Aptitude_Score'], c=y, cmap='bwr', alpha=0.7)
plt.title("CGPA vs Aptitude Score")
plt.xlabel("CGPA")
plt.ylabel("Aptitude Score")
plt.show()

sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt='d', cmap='Blues')
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix Heatmap")
plt.show()

