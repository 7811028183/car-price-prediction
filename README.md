# 🚗 Car Price Prediction

A Machine Learning regression project that predicts the estimated price of a used car based on its specifications and usage information.

## 🎯 Objective

The goal of this project is to build a regression model that estimates a car's price using features such as:

* Manufacturing year
* Kilometers driven
* Engine capacity
* Horsepower
* Mileage
* Number of previous owners

## 📊 Dataset

The dataset is stored in `car_data.csv`.

### Features

| Feature     | Description                          |
| ----------- | ------------------------------------ |
| Year        | Manufacturing year of the car        |
| Km Driven   | Total kilometers driven              |
| Engine CC   | Engine capacity in cubic centimeters |
| Horsepower  | Engine power                         |
| Mileage     | Fuel efficiency in km/l              |
| Owner Count | Number of previous owners            |

### Target

`car_price` — estimated car price in Indian Rupees.

## 🤖 Machine Learning Model

The project uses **Linear Regression** from Scikit-learn.

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn

## 📈 Model Evaluation

The model achieved:

**R² Score: 0.96**

Other evaluation metrics:

* Mean Absolute Error: ₹24,430.98
* Mean Squared Error: 891,954,905.01

The project also compares actual and predicted car prices.

## 🔍 Example Prediction

Example car:

* Year: 2020
* Kilometers Driven: 25,000
* Engine: 1498 cc
* Horsepower: 100 HP
* Mileage: 18.5 km/l
* Owner Count: 1

**Predicted Price: ₹7,25,662.89**

## 📊 Visualization

The project generates an Actual vs Predicted Car Price chart:

`car_price_prediction.png`

## ▶️ How to Run

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python car_price_prediction.py
```

## 📁 Project Structure

```text
car-price-prediction/
│
├── car_price_prediction.py
├── car_data.csv
├── car_price_prediction.png
├── README.md
└── requirements.txt
```

## 🚀 Future Improvements

* Use a larger real-world car dataset
* Add car brand and model
* Add fuel type and transmission
* Compare multiple regression algorithms
* Perform cross-validation
* Build a web interface
* Deploy the model as a web application

## 👨‍💻 Author

**Adak Amit**

B.Tech Computer Science & Engineering
