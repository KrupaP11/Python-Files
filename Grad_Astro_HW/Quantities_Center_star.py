## In this code I will be solving question 4 
#	from Homework 1 of Graduate astrophysics 1 class

import numpy as np
from scipy.integrate import quad
import math

# Constants
M_sun = 1.989E33 			# [g]
R_sun = 6.957E10 			# [cm]
G = 6.67E-8		 			# [dyne g^2 cm^-2]
mu = 0.62 		 			# [unitless]
m_H = 1.6726E-24 			# [g]
k_B = 1.3807E-16 			# [erg/K]

# Solving part a

print("\na) Solving the integral for mean density")
I_1 = lambda x: x**2
I_2 = lambda x: 3*math.exp(-10*x)*x**2

I1, err1 = quad(I_1, 0, 0.11)
I2, err2 = quad(I_2, 0.11, 0.98)

rho_m = 3*(I1 + I2)

#rho_central = quad(I_1, 0, 0.11) + quad(I_2, 0.11, 0.98)

print(f"Mean density is: {rho_m}")

# Solving part b

print("\nb) Solving the integral for central pressure")

P_1 = lambda x: x/3
P_2 = lambda x: (3*math.exp(-10*x) * (0.0058462 - 0.003*math.exp(-10*x)*(100*x**2 + 20*x + 2)) )/ x**2

P1, err1 = quad(P_1, 0, 0.11)
P2, err2 = quad(P_2, 0.11, 0.98)

P_c = 4 * math.pi * (P1 + P2)

print(f"Central pressure is: {P_c}")


### Solving part d

print("\nd) Now solving central density, pressure, and temperature for 1 solar mass star")


rho_central_1 = (M_sun * 3) / (4 * math.pi * (R_sun)**3 * rho_m)

print(f"Central density for 1 solar mass star is: {rho_central_1} [g*cm^-3]")

pressure_central_1 = P_c * G * R_sun**2 * rho_central_1**2

print(f"Central pressure for 1 solar mass star is: {pressure_central_1} [dyne * cm^-2]")

temp_central_1 = (pressure_central_1 * mu * m_H) / (k_B * rho_central_1)

print(f"Central temperature for 1 solar mass star is: {temp_central_1} [K]")


### Solving part e

print("\ne) Now solving central density, pressure, and temperature for 60 solar mass star")

R_star = 1.4 * (60**(0.5)) * R_sun

rho_central_60 = (60 * M_sun * 3) / (4 * math.pi * R_star**3 * rho_m)

print(f"Central density for 60 solar mass star is: {rho_central_60} [g*cm^-3]")

pressure_central_60 = P_c * G * R_star**2 * rho_central_60**2

print(f"Central pressure for 60 solar mass star is: {pressure_central_60} [dyne * cm^-2]")

temp_central_60 = (pressure_central_60 * mu * m_H) / (k_B * rho_central_60)

print(f"Central temperature for 60 solar mass star is: {temp_central_60} [K]")

