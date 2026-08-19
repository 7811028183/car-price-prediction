import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load dataset

data = pd.read_csv("car_data.csv")

print("Dataset loaded successfully!")

print("\nFirst 5 records:")
print(data.head())

# Features and target

X = data[
[
"year",
"km_driven",
"engine_cc",
"horsepower",
"mileage",
"owner_count"
]
]

y = data["car_price"]

# Split dataset

X_train, X_test, y_train, y_test = train_test_split(
X,
y,
test_size=0.2,
random_state=42
)

# Create and train model

model = LinearRegression()
model.fit(X_train, y_train)

print("\nModel trained successfully!")

# Predictions

y_pred = model.predict(X_test)

# Model evaluation

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")
print("Mean Absolute Error: ₹{:.2f}".format(mae))
print("Mean Squared Error: {:.2f}".format(mse))
print("R2 Score: {:.2f}".format(r2))

# Actual vs predicted prices

comparison = pd.DataFrame({
"Actual Price": y_test.values,
"Predicted Price": y_pred.round(2)
})

print("\nActual vs Predicted:")
print(comparison)

# New car prediction

new_car = pd.DataFrame({
"year": [2020],
"km_driven": [25000],
"engine_cc": [1498],
"horsepower": [100],
"mileage": [18.5],
"owner_count": [1]
})

predicted_price = model.predict(new_car)[0]

print("\nNew Car Price Prediction:")
print("Year: 2020")
print("Kilometers Driven: 25,000")
print("Engine: 1498 cc")
print("Horsepower: 100 HP")
print("Mileage: 18.5 km/l")
print("Owner Count: 1")
print("Predicted Price: ₹{:,.2f}".format(predicted_price))

# Visualization

plt.figure(figsize=(8, 5))

plt.scatter(
y_test,
y_pred
)

plt.xlabel("Actual Car Price")
plt.ylabel("Predicted Car Price")
plt.title("Actual vs Predicted Car Price")

plt.tight_layout()

plt.savefig("car_price_prediction.png")
plt.close()

print("\nChart saved as car_price_prediction.png")
