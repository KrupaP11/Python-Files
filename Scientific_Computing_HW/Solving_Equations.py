# In this script I will be solving the computer problems assigned for homework 1

# Each section will be divided by different functions. 
# Some of the sections have more computer problems assigned so I may create
#	sub functions within the section function.

import numpy as np

# The function below implements question 1 from section 1.1
def Q1():

	def bisection(f, a, b, tol):
	
		if np.sign(f(a)) == np.sign(f(b)):
			raise Exception("The bounds a and b need to have different signs")
	
		m = (a + b) / 2
	
		if (b-a) / 2 <= tol:
			return m
	
		elif np.sign(f(a)) == np.sign(f(m)):
			return bisection(f, m, b, tol)
	
		elif np.sign(f(b)) == np.sign(f(m)):
			return bisection(f, a, m, tol)
	
		return 

	f1 = lambda x: x**3 - 9
	f2 = lambda x: 3 * x**3 + x**2 - x - 5
	f3 = lambda x: (np.cos(x))**2 + 6 - x

	m1 = bisection(f1, a=2, b=3, tol=0.5e-6)
	m2 = bisection(f2, a=1, b=2, tol=0.5e-6)
	m3 = bisection(f3, a=6, b=7, tol=0.5e-6)

	print(f"The root for function 1 is: {m1}")
	print(f"The root for function 2 is: {m2}")
	print(f"The root for function 3 is: {m3}")

	return

# The function below implements question 1 from section 1.2
def Q2():

	def fixed_point(f, x0, tol, max_iter=1000):
		x_old = x0

		for i in range(max_iter):
			x_new = f(x_old)

			if np.abs(x_new - x_old) < tol:
				return x_new

			x_old = x_new

		raise Exception("Did not converge within max_iter")
		return


	f1 = lambda x: (2*x + 2)**(1/3)
	f2 = lambda x: np.log(7 - x)
	f3 = lambda x: np.log(4 - (np.sin(x)))

	root1 = fixed_point(f1, x0=1, tol=0.5e-8)
	root2 = fixed_point(f2, x0=1, tol=0.5e-8)
	root3 = fixed_point(f3, x0=1, tol=0.5e-8)

	print(f"The root of function 1 is: {root1}")
	print(f"The root of function 2 is: {root2}")
	print(f"The root of function 3 is: {root3}")


	return 


# The function below implements question 1 from section 1.4
def Q3():

	def Newton_method(f, f_prime, x0, tol, max_iter=1000):

		x_old = x0
		for i in range(max_iter):
			x_i = x_old - (f(x_old) / f_prime(x_old) )

			if np.abs(x_i - x_old) < tol:
				return x_i

			x_old = x_i

		raise Exception("Did not converge within max_iter")
		return

	f1 = lambda x: x**3 - 2*x - 2
	f1_prime = lambda x: 3*x**2 - 2

	f2 = lambda x: np.exp(x) + x - 7
	f2_prime = lambda x: np.exp(x) + 1

	f3 = lambda x: np.exp(x) + np.sin(x) - 4
	f3_prime = lambda x: np.exp(x) - np.cos(x)

	root1 = Newton_method(f1, f1_prime, x0=1, tol=0.5e-8)
	root2 = Newton_method(f2, f2_prime, x0=1, tol=0.5e-8)
	root3 = Newton_method(f3, f3_prime, x0=1, tol=0.5e-8)

	print(f"The root of function 1 is: {root1}")
	print(f"The root of function 2 is: {root2}")
	print(f"The root of function 3 is: {root3}")


	return

# The function below implements question 1 from section 1.5

def Q4():

	def Secant_method(f, x0=1, x1=2, tol=0.5e-8, max_iter=1000):

		x_old = x0
		for i in range(max_iter):

			xi = x1 - (f(x1) * (x1 - x_old)) / (f(x1) - f(x_old))

			if np.abs(xi - x1) < tol:
				return xi

			x_old = x1
			x1 = xi

		raise Exception("Did not converge within max_iter")
		return

	f1 = lambda x: x**3 - 2*x - 2
	f2 = lambda x: np.exp(x) + x - 7
	f3 = lambda x: np.exp(x) + np.sin(x) - 4

	root1 = Secant_method(f1)
	root2 = Secant_method(f2)
	root3 = Secant_method(f3)

	print(f"The root of function 1 is: {root1}")
	print(f"The root of function 2 is: {root2}")
	print(f"The root of function 3 is: {root3}")

	return



def main():

	# Question 1 from section 1.1
	print(f"\nSolving bisection question 1\n")
	Q1()
	print(f"\nSolving fixed point iteration question 1\n")
	Q2()
	print(f"\nSolving Newton's Method question 1\n")
	Q3()
	print(f"\nSolving Secant Method question 1\n")
	Q4()


	return 



if __name__ == "__main__":
	main()