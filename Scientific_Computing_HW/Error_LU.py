# In this script I will be solving the computer problems assigned for homework 2

# Each section will be divided by different functions. 
# Some of the sections have more computer problems assigned so I may create
#	sub functions within the section function.

import numpy as np
import sympy as sp
import math
from scipy.optimize import fsolve


def Q1():

	def multiplicity():
		# Find the multiplicity of the root r = 0
		#	for f(s) = sin(x) - x
		# Then find the root with intial guess of x = 0.1
		# What are the forward and backward error of the x = 0.1

		# Checking for multiplicity
		x = sp.symbols('x')
		
		fs = sp.sin(x) - x       # symbolic version (for sp.diff)
		f = sp.lambdify(x, fs, 'numpy')    # numeric version (for fsolve)

		r = 0

		m = next(m for m in range(10) if sp.diff(fs, x, m).subs(x, r) != 0)

		# Solving for root
		x_a = fsolve(f, 0.1)[0]

		# Solving for Forward error
		FE = abs(r - x_a)

		# Solving for Backward error
		BE = abs(f(x_a))

		print(f"For sin(x) - x \nThe approximate root is {x_a}.")
		print(f"The forward error is {FE} \nThe Backward error is {BE}")

		return

	def error_mag():

		# Using this formula r = \epsilong g(r) / f'(r) 
		# to find root near r = 4. 
		# Then find the error magnification factor
		# use the fsolve to check the approximation
		epsilon = -10**(-6)

		f = lambda x: (x - 1) * (x - 2) * (x - 3) * (x - 4) - 10**(-6) * x**6
		g = lambda x: x**6

		f_prime = math.factorial(3)

		# real root
		r = 4

		delta_r = -1 * epsilon * g(r) / f_prime
		r_a = r + delta_r

		print(f"Approximate root with 1.21 is {r_a}")

		error_mag = abs(g(r)) / (r * f_prime)

		print(f"The error magnification is: {error_mag}")

		r_fsolve = fsolve(f, 4)[0]

		print(f"The actual answer is: {r_fsolve}")
		return


	print(f"Calling question 1 of 1.3")
	multiplicity()

	print(f"\nCalling question 5 of 1.3")
	error_mag()
	return


def Q2(A, b):

	# Put together naive gaussian elimination to solve
	# the system shown in exercise 2 a

	A = np.array(A, dtype=float)
	b = np.array(b, dtype=float)

	n = len(b)

	x = np.zeros(n)

	# Elimination part

	for j in range(n-1):
		if abs(A[j,j]) < np.finfo(float).eps:
			raise ValueError("zero pivot encountered")
		
		for i in range(j+1, n):
			mult = A[i, j] / A[j, j]

			for k in range(j+1, n):
				A[i, k] = A[i, k] - mult * A[j, k]

			b[i] = b[i] - mult * b[j]


	# For backsub
	for i in range(n - 1, -1, -1):
		for j in range(i+1, n):
			b[i] = b[i] - A[i, j] * x[j]
		x[i] = b[i] / A[i, i]

	return x



def Q3(A):

	A = np.array(A, dtype=float)
	n = len(A)
	L = np.eye(n)

	for j in range(n-1):
		if abs(A[j,j]) < np.finfo(float).eps:
			raise ValueError("zero pivot encountered")
		
		for i in range(j+1, n):
			mult = A[i, j] / A[j, j]

			L[i, j] = mult

			for k in range(j+1, n):
				A[i, k] = A[i, k] - mult * A[j, k]

	U = np.triu(A)
	
	print(f"The Upper Triangular matrix:\n{U}")
	print(f"The Lower Triangular matrix:\n{L}")
	print(f"Check L @ U:\n{L @ U}")
	return

def main():

	# Question 1 from section 1.1
	print(f"\nSolving Limits of Accuracy questions\n")
	Q1()
	print(f"\nSolving Gaussian Elimition questions\n")
	A = [[ 2, -2, -1],
	     [ 4,  1, -2],
	     [-2,  1, -1]]
	b = [-2, 1, -3]
	x = Q2(A, b)
	print(f"The solution is: {x}")
	print(f"Check with numpy: {np.linalg.solve(A, b)}")

	print(f"\nSolving LU Factorization questions\n")

	A = [[3, 1, 2],
		 [6, 3, 4],
		 [3, 1, 5]]
	Q3(A)
	return 



if __name__ == "__main__":
	main()

