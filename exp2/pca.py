import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

df=pd.read_csv('pca.csv')
x=df.drop('Student', axis=1)
scaler=StandardScaler()
x_scaled=scaler.fit_transform(x)
pca=PCA(n_components=2)
pca_pred=pca.fit_transform(x_scaled)
print(pca_pred)
explained_variance=pca.explained_variance_ratio_
print(explained_variance)

plt.scatter(pca_pred[:,0],pca_pred[:,1])
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.show()