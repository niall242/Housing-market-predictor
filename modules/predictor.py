import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

class Predictor:
    def __init__(self):
        self.model = LinearRegression() # trying to find a line of best fit through the price data

    def train(self, X, y) -> None:  # x is the time, y is the price
        self.model.fit(X, y)

    def validate(self, X_val, y_val):
        preds = self.model.predict(X_val)   # predict is scikit-learn’s method

        # sklearn sometimes returns odd shapes, so flatten both arrays to 1-D
        y_val = np.asarray(y_val).ravel()
        preds = np.asarray(preds).ravel()

        # mae is basically measuring how good the prediction is
        mae = mean_absolute_error(y_val, preds)

        return {"MAE": float(mae)}


    def forecast(self, X_future) -> np.ndarray:
        return self.model.predict(X_future) # this uses the fitted line to predict future prices
