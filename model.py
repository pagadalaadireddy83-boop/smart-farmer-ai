# Smart Farmer AI - Machine Learning Model

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample dataset (temporary)
data = {
    "rainfall": [300, 500, 700, 900, 1200],
    "temperature": [30, 32, 34, 36, 38],
    "yield": [10, 15, 20, 22, 25]
}

df = pd.DataFrame(data)

X = df[["rainfall", "temperature"]]
y = df["yield"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

# Prediction example
rainfall = float(input("Enter rainfall (mm): "))
temperature = float(input("Enter temperature (°C): "))

prediction = model.predict([[rainfall, temperature]])
print("Predicted Crop Yield:", round(prediction[0], 2), "quintals/acre")
