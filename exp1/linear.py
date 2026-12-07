import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import mean_squared_error, r2_score

df=pd.read_csv('salary.csv')
print(df.head())

x=df[['Experience']]
y=df['Salary']

x_train,x_test,y_train , y_test=train_test_split(x,y,test_size=0.2,random_state=42)

model=LinearRegression()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)

print("Mean Squared Error: ", mean_squared_error(y_test,y_pred))
print("R2 Score: ", r2_score(y_test,y_pred))
print("actual salaries:", y_test.values)
print("predicted salaries:", y_pred)

pred=model.predict([[12]])
print("Predicted salary for 12 years of experience: ", pred[0])

plt.scatter(x,y,color='blue')
plt.plot(x_test,y_pred,color='red')
plt.title("Experience Vs Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.show()
