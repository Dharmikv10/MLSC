
import pandas as pd
from minisom import MiniSom
from sklearn.preprocessing import MinMaxScaler

# 1. Load dataset
df = pd.read_csv("air_quality.csv")

# 2. Select features
features = ["CO", "NO2", "NOx", "Benzene", "Temperature", "Humidity"]
X = df[features]

# 3. Normalize data
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# 4. Create and train SOM
som = MiniSom(5, 5, X_scaled.shape[1])
som.random_weights_init(X_scaled)
som.train_random(X_scaled, 100)

# 5. Find clusters
clusters = [som.winner(x) for x in X_scaled]
df["Cluster"] = clusters

# 6. Calculate pollution score
score = df[["CO", "NO2", "NOx", "Benzene"]].mean(axis=1)

# 7. Divide pollution into LOW, MEDIUM, HIGH
df["Pollution"] = pd.qcut(
    score,
    3,
    labels=["LOW", "MEDIUM", "HIGH"]
)

# 8. Display results
print("SOM Training Completed!")

print("\nClusters:")
print(df["Cluster"].value_counts())

print("\nPollution Levels:")
print(df["Pollution"].value_counts())

print("\nFirst 10 Records:")
print(df[["Cluster", "Pollution"]].head(10))

print("\nQuantization Error:")
print(som.quantization_error(X_scaled))
