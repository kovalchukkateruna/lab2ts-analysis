import pandas as pd
import numpy as np
import os

from regression_model import polynomial_regression, forecast
from quality_metrics import rmse, mape
from plot_utils import plot_regression, plot_forecast, plot_residuals

# === 1. Створення директорій ===

os.makedirs(r"D:\Desktop\project_l2\data", exist_ok=True)
os.makedirs(r"D:\Desktop\project_l2\plots", exist_ok=True)

# === 2. Зчитування даних ===
df = pd.read_excel(r"D:\Desktop\project_l2\data\Oschadbank_USD_EUR_PLN.xlsx")

y = df["Нбу USD"].dropna().values
x = np.arange(len(y))

# === 3. Поліноміальна регресія ===
model, coeffs = polynomial_regression(x, y)
y_fit = model(x)

# === 4. Прогноз на 0.5 інтервалу ===
future_len = len(x) // 2
x_future = np.arange(len(x), len(x) + future_len)
y_future = forecast(model, x_future)

# === 5. Залишки ===
residuals = y - y_fit

# === 6. Метрики ===
rmse_value = rmse(y, y_fit)
mape_value = mape(y, y_fit)

# === 7. Побудова графіків ===
plot_regression(x, y, y_fit)
plot_forecast(x, y, x_future, y_future)
plot_residuals(residuals)

# === 8. Збереження статистики ===
out = pd.DataFrame({
    "RMSE": [rmse_value],
    "MAPE": [mape_value]
})

out.to_excel(r"D:\Desktop\project_l2\data\regression_results.xlsx", index=False)

print("Готово! Результати ЛР2 створені.")
