The Car Price Prediction System is a web-based application designed to estimate the resale value of a car based on key features such as model, year, fuel type, mileage, and ownership details. The system is developed using HTML for the user interface and Flask as the backend framework, which connects the web form with the trained machine learning model. The prediction is performed using the Linear Regression algorithm, a supervised learning technique that identifies the linear relationship between input features and the car price. By learning from historical car data, the model calculates coefficients for each feature and uses them to predict an accurate and reliable price, making the system simple, efficient, and suitable for real-time predictions.

**Setting environment**

*Creating a enviroment*
```Console
python -m venv .venv
```
*Activate the environment*
```console
\.venv\Scripts\Activate
```
*Upgrade pip*
```console
python -m pip install --upgrade pip
```
*Installing Packages*
```console
python -m pip install -r requirements.txt
```
*How to run*
```console
python app.py
```
