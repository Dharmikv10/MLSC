import pandas as pd
import matplotlib.pyplot as plt 
from sklearn.model_selection import train_test_split 
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.preprocessing import StandardScaler

df=pd.read_csv('lda.csv')
x=df.drop(['Student','Result'], axis=1)
y=df['Result']
scaler=StandardScaler()
x_scaled=scaler.fit_transform(x)
lda=LinearDiscriminantAnalysis(n_components=1)
x_lda=lda.fit_transform(x_scaled,y)
print(x_lda)

plt.scatter(x_lda[:,0], y)
plt.xlabel('LDA Component 1')
plt.ylabel('Result')
plt.show()
