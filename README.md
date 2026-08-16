\# 🚗 Car Price Prediction



A Machine Learning project that predicts the selling price of used cars based on features such as present price, manufacturing year, kilometers driven, fuel type, selling type, transmission, and previous owners.



\## 📌 Project Objective



The objective of this project is to build a regression model that can estimate the selling price of a used car using historical car data.



\## 📊 Dataset



Dataset: Car Price Prediction – Used Cars



Source: Kaggle



The dataset contains \*\*301 car records\*\* and \*\*9 columns\*\*.



\### Features



\- `Car\_Name` – Name of the car

\- `Year` – Manufacturing year

\- `Present\_Price` – Current/original price of the car

\- `Driven\_kms` – Kilometers driven

\- `Fuel\_Type` – Petrol, Diesel, or CNG

\- `Selling\_type` – Dealer or Individual

\- `Transmission` – Manual or Automatic

\- `Owner` – Number of previous owners



\### Target



\- `Selling\_Price` – Selling price of the used car



\## 🔍 Exploratory Data Analysis



The project includes:



\- Dataset inspection

\- Missing value checking

\- Statistical analysis

\- Feature distribution analysis

\- Correlation analysis

\- Correlation heatmap

\- Categorical feature analysis

\- Actual vs Predicted price visualization

\- Random Forest feature importance



\## ⚙️ Machine Learning Workflow



```text

Dataset

&#x20;  ↓

Data Exploration

&#x20;  ↓

Data Cleaning \& Validation

&#x20;  ↓

Feature / Target Selection

&#x20;  ↓

Train-Test Split

&#x20;  ↓

Categorical Feature Encoding

&#x20;  ↓

Model Training

&#x20;  ↓

Model Evaluation

&#x20;  ↓

Feature Importance

&#x20;  ↓

Model Saving

&#x20;  ↓

New Car Price Prediction

🤖 Models Used


1\. Linear Regression



Linear Regression was used as the baseline model.



Metric	Score

MAE	1.22

RMSE	1.87

R²	0.85


2\. Random Forest Regressor



Random Forest was used to capture more complex relationships between the car features and selling price.



Metric	Score

MAE	0.61

RMSE	0.93

R²	0.96


🏆 Best Model



Random Forest Regressor



It achieved an R² score of 0.96 on the test set.



Note: R² = 0.96 means the model explains approximately 96% of the variation in the test-set selling prices. It should not be described as "96% prediction accuracy."



📈 Feature Importance



The Random Forest model identified the following as the most important features:



Present\_Price – 0.884

Year – 0.057

Driven\_kms – 0.035

Transmission features

Fuel type features

Selling type features

Owner



Present\_Price was by far the most influential feature in the trained model.



💾 Saved Model



The trained Random Forest pipeline is saved as:



models/car\_price\_model.pkl



The saved pipeline contains both the preprocessing steps and the trained model.



🚗 Example Prediction



Example input:



Year: 2018

Present Price: 9.5 lakh

Driven KMs: 30,000

Fuel Type: Petrol

Selling Type: Dealer

Transmission: Manual

Owner: 0



Predicted selling price:



₹8.12 lakh


▶️ How to Run


1\. Activate the environment

conda activate codealpha\_ds

2\. Navigate to the project

cd CodeAlpha\_CarPricePrediction

3\. Run the prediction script

python src/predict.py

4\. Run the notebook



Open:



notebooks/01\_car\_price\_analysis.ipynb



Select the codealpha\_ds Python 3.11 environment and run the cells.



📁 Project Structure


CodeAlpha\_CarPricePrediction/

│

├── data/

│   └── car data.csv

│

├── models/

│   └── car\_price\_model.pkl

│

├── notebooks/

│   └── 01\_car\_price\_analysis.ipynb

│

├── src/

│   └── predict.py

│

└── README.md


🛠️ Technologies Used


Python

Pandas

NumPy

Matplotlib

Seaborn

Scikit-learn

Joblib

Jupyter Notebook


🎯 Conclusion



A complete machine learning pipeline was developed to predict used-car selling prices.



Two regression models were compared, and the Random Forest Regressor performed better than Linear Regression, achieving an R² score of 0.96 on the test set.



The trained model was saved and successfully used to predict the price of a new car.

---------------------------------------------------------------------------------------------------------------------------

👩‍💻 Author



Sivani E R



Computer Science Engineering Student

Sahrdaya College of Engineering & Technology

