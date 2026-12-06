# In this script I will solve homework 5 questions

import numpy as np
import matplotlib.pyplot as py


def Least_Squares():

	def Q1():

		# Form the norm equations and compute the least squares solution 
		# 	and the 2-norm error for the following

		A = np.array([[3, -1, 2],
					 [4, 1, 0],
					 [-3, 2, 1],
					 [1, 1, 5],
					 [-2, 0, 3]])

		b = np.array([10, 10, -5, 15, 0])

		norm_A = A.T @ A

		norm_b = A.T @ b

		x = np.linalg.solve(norm_A, norm_b)

		r = b - A @ x

		error = np.sqrt(r**2)

		print(f"\nThe x-values are: {x}")
		print(f"The residulas are: {r}")
		print(f"The 2-norm error is: {error}")

		return


	def Q9():

		# Let x be 11 evenly spaced points in [2, 4].
		#	and y_i = 1 + xi+xi^2+...+xi^d
		#	 Use norm equations to combite the ppolynomial for d = 5

		x = np.array(np.linspace(2, 4, 11))

		y = 1 + x[0] + x[1]**2 + x[2]**3 + x[3]**4 + x[4]**5

		for d in [5, 6, 8]:

			y = sum(x**j for j in range (d+1))

			A = np.column_stack([x**j for j in range(d+1)])

			norm_A = A.T @ A
			norm_b = A.T @ y

			c = np.linalg.solve(norm_A, norm_b)

			error = np.max(np.abs(c-1))

			print(f"\nd = {d}")
			print(f"c = {c}")
			print(f"Max error in c  = {error}")

		return

	Q1()
	Q9()

	return


def Differentiation():

	def Q1():

		return

	def Q3():

		return

	def Q5():

		return

	return


def main():

	# Call each major function
	print("Solving computing questions from Least Squares")
	Least_Squares()

	return

if __name__ == '__main__':
	main()

