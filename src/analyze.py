# analyze.py

import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import norm
from sklearn.metrics import r2_score
import matplotlib.pyplot as plt

KB = 1.38064852 * (10 ** -23)

def calculate_wave_vector(refractive_index, wavelength_nm, scattering_angle_deg):
    import numpy as np
    q = (4 * np.pi * refractive_index / wavelength_nm) * np.sin(np.deg2rad(scattering_angle_deg / 2))
    return q

def beta_average_data_points(tau_data, g2_data, data_points):
    y = g2_data[:data_points]
    beta_value = np.mean(y)
    return beta_value

def beta_polyfit(tau_data, g2_data, degree, points):
    x = tau_data[:points]
    y = g2_data[:points]
    p = np.polyfit(x, y, degree)
    beta_value = np.poly1d(p)(0)
    return beta_value

def calculate_mono_exponential_fit(tau_data, g1_data):
    def mono_dis_func(x, gamma):
        return np.exp(-gamma * x)
    popt, _ = curve_fit(mono_dis_func, tau_data, g1_data, p0=[1])
    gamma = popt[0]
    return gamma, mono_dis_func(tau_data, gamma)

def method_of_cumulants_fit(tau_data, g1_data, order):
    # Fit cumulant functions of given order (1-4)
    # Return parameters and fit curve
    def func_1(x, gamma):
        return np.exp(-gamma * x)
    def func_2(x, gamma, k2):
        return np.exp(-gamma * x + 0.5 * k2 * x**2)
    def func_3(x, gamma, k2, k3):
        return np.exp(-gamma * x + 0.5 * k2 * x**2 - (1/6) * k3 * x**3)
    def func_4(x, gamma, k2, k3, k4):
        return np.exp(-gamma * x + 0.5 * k2 * x**2 - (1/6) * k3 * x**3 + (1/24) * k4 * x**4)

    funcs = {1: func_1, 2: func_2, 3: func_3, 4: func_4}
    func = funcs.get(order, func_4)
    p0 = [1]*order
    popt, _ = curve_fit(func, tau_data, g1_data, p0=p0)
    fit_data = func(tau_data, *popt)
    return popt, fit_data

def plot_size_distribution(mean, variance):
    std = np.sqrt(variance)
    x = np.linspace(mean - 4*std, mean + 4*std, 100)
    y = norm.pdf(x, mean, std)
    plt.plot(x, y)
    plt.xlabel("Hydrodynamic Radius (nm)")
    plt.ylabel("Probability Density")
    plt.title("Normal Distribution of Hydrodynamic Radius")
    plt.grid(True)
    plt.show()

# More analysis functions like beta calculation from data could be added here
