import pandas as pd
from sklearn.linear_model import LinearRegression

# Load Dataset
df = pd.read_csv("car_data.csv")

# Features
X = df[["Year", "Kilometers_Driven"]]

# Target
y = df["Price"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Sample Car
sample_car = [[2021, 25000]]

prediction = model.predict(sample_car)

print(
    "Predicted Car Price:",
    int(prediction[0])
)