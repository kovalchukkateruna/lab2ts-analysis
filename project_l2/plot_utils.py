import matplotlib.pyplot as plt
import os

def ensure_plots_dir():
    if not os.path.exists("project_l2/plots"):
        os.makedirs("project_l2/plots")

def save_plot(name):
    ensure_plots_dir()
    plt.savefig(f"project_l2/plots/{name}", dpi=200)
    plt.close()

def plot_regression(x, y, y_fit):
    plt.figure(figsize=(12, 6))
    plt.plot(x, y, label="Реальні дані USD")
    plt.plot(x, y_fit, label="Поліноміальна апроксимація")
    plt.legend()
    plt.grid()
    save_plot("usd_polyfit.png")

def plot_forecast(x, y, x_future, y_future):
    plt.figure(figsize=(12, 6))
    plt.plot(x, y, label="Реальні дані")
    plt.plot(x_future, y_future, label="Прогноз")
    plt.legend()
    plt.grid()
    save_plot("usd_forecast.png")

def plot_residuals(res):
    plt.figure(figsize=(12, 6))
    plt.plot(res, label="Залишки")
    plt.grid()
    save_plot("usd_residuals.png")
