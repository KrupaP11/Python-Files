# Solving question 4 from Homework 3

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# The solve_ivp needs a function, interval, intial value

# We will try different n
n_values = [0.5, 1.5, 3, 5, 10]

# intial condition [theta, theta']
y_0 = [1, 0]

# span of the x parameter 
x_span = [1E-6, 20]

# \theta'' = -2/x * theta' - theta^n
# Defining the equation
def lane_emden(xi, y, n):

	theta, dtheta = y

	# max so theta can't go below 0
	d_dtheta = -2/xi * dtheta - max(theta, 0)**n

	return [dtheta, d_dtheta] #[theta', theta'']


# Plotting

# points to report the solution at, for smooth curves
xi_grid = np.linspace(x_span[0], x_span[1], 2000)  

for n in n_values:
	ans = solve_ivp(lane_emden, x_span, y_0, args=(n,), t_eval=xi_grid)
    
	xi = ans.t
	theta = ans.y[0]

	# Checking once again
	inside = theta >= 0

	plt.plot(xi[inside], theta[inside], label=f"n = {n}")

	# approximate surface: first point where theta goes negative
	if np.any(~inside):
		print(f"n = {n}: theta reached surface at about xi = {xi[~inside][0]:.3f}")
	else:
		print(f"n = {n}: theta never reached surface before xi = {x_span[1]}")


plt.axhline(0, color="gray", linewidth=0.8)
plt.xlabel(r"$\xi$")
plt.ylabel(r"$\theta$")
plt.title("Lane–Emden solutions")
plt.legend()
plt.savefig("./theta_vs_xi_plot.png")