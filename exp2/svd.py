import pandas as pd
import numpy as np

df=pd.read_csv('svd.csv')
x=df.select_dtypes(include=[np.number])
U,S,VT=np.linalg.svd(x,full_matrices=False)
print("Umatrix:\n",U)
print("S matrix:\n",S)
print("VT matrix:\n",VT)
