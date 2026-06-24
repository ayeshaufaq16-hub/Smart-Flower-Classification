from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
import pickle

print("1. Imports Loaded")

iris = load_iris()
print("2. Dataset Loaded")

X = iris.data
y = iris.target

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("3. Scaling Complete")

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)

print("4. Train Test Split Complete")

model = KNeighborsClassifier(n_neighbors=5)

print("5. Model Created")

model.fit(X_train, y_train)

print("6. Model Trained")

with open("model.pkl", "wb") as f:
    pickle.dump((model, scaler), f)

print("7. Model Saved Successfully!")