import numpy as np

def polynomial_regression(x, y, degree=2):
    coeffs = np.polyfit(x, y, degree)
    model = np.poly1d(coeffs)
    return model, coeffs

def forecast(model, x_future):
    return model(x_future)
