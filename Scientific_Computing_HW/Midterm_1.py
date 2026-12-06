# This program covers chapter 1 and chapter 2 of Numerical Analysis book

import numpy as np
from scipy.optimize import fsolve

#Caldulate the cube roots of the following function using bisection method

def Bisection(a, b, tol):

	f = lambda x: x**3 - 2

	if np.sign(f(a)) == np.sign(f(b)):
		raise Exception("The bounds a and b need to have different signs")

	i = 0

	while (b - a)/2 > tol:

		c = (a + b)/2
		
		f_c = f(c)

		if f_c == 0:
			break

		if np.sign(f(a)) == np.sign(f_c):
			a = c

		else:
			b = c

		i += 1
	
	xc = (a + b) / 2

	return xc, i

# Calucate the FPI for f(x) and show that it's true for g(x). 
#	Find GPI to six correct decimal places. Report the number of steps

def FPI(f, x0, tol, maxiters):

	x_old = x0

	for i in range(maxiters):
		x_new = f(x_old)

		if np.abs(x_new - x_old) < tol:
			return x_new, i

		x_old = x_new

	raise Exception("Did not converge within max_iter")


# Calculate the root of f(x) near r = 4. 
# Find error mag factor and check with in build function

def error_mag():
	r = 4

	f = lambda x: (x - 1) * (x - 2) * (x - 3) * (x - 4)

	eps = 1E-6

	g = lambda x: x**6

	f_prime = 3*2*1

	delta_r = eps * g(r) / f_prime
	r_a = r + delta_r

	f_star = lambda x: f(x) - eps * g(x)
	
	r_star = fsolve(f_star, 4)

	error_mag = np.abs(g(r)) / np.abs(r * f_prime)

	print(f"The approximate root is: {r_a}")
	print(f"The acutal root using fsolve is: {r_star}")
	print(f"Error magnification: {error_mag}")

	return


# Use 2.1.1

def Source_error():
	n = 6

	A = np.array([[5 / (i + 2*j - 1) for j in range(1, n+1)] for i in range(1, n+1)])

	x = np.ones(n)

	b = A @ x

	xa = np.linalg.solve(A, b)

	FE = np.linalg.norm(xa - x, np.inf)
	rel_FE = FE / np.linalg.norm(x, np.inf)

	residual = b - A@xa
	rel_BE = np.linalg.norm(residual, np.inf) / np.linalg.norm(b, np.inf)

	mag_factor = rel_FE / rel_BE

	cond_A = np.linalg.cond(A, np.inf)

	print(f"n = {n}")
	print(f"  computed solution xc = {xa}")
	print(f"  relative forward error   = {rel_FE:.6e}")
	print(f"  relative backward error  = {rel_BE:.6e}")
	print(f"  error magnification factor = {mag_factor:.6e}")
	print(f"  cond_inf(A) = {cond_A:.6e}")

	return xa, rel_FE, mag_factor, cond_A


def Jacobi():
	n = 100
	b = np.ones(n); b[0] = b[-1] = 2

	x = np.zeros(n)
	A = 3*x.copy(); y[:-1] -= x[1:]; y[1:] -= x[:-1]

	d = a.diagonal()                # extract diagonal of a
	r = a - sp.diags(d)             # r is the remainder
	x = np.zeros(n)                 # initialize vector x
	steps = 0

	while np.max(np.abs(x - 1)) >= 0.5e-6:   # until 6 correct decimals
		x = (b - r @ x) / d
		steps += 1

	return x, steps


def gauss_seidel():
	n = 100
	b = np.ones(n); b[0] = b[-1] = 2

	x = np.zeros(n)
	A = 3*x.copy(); y[:-1] -= x[1:]; y[1:] -= x[:-1]

	



def main():

	print("Solving question 5 from section 1.1")
	print("Starting interval [1, 2]")
	
	xc, i = Bisection(a=1, b=2, tol=0.5E-8)
	print(f"The crittical point if {xc}")
	print(f"The number of steps is {i}")

	print("\nSolving question 5 from section 1.2")
	f = lambda x: np.cos(x)
	g = lambda x: (np.cos(x))**2

	x_f, i_f = FPI(f, x0 = 0, tol = 0.5E-6, maxiters = 200)
	print(f"f(x) converges to {x_f} at {i_f} steps")

	print(f"g(x) doesn't converge with FPI")


	f_prime = lambda x: -1 * np.sin(x)

	if np.abs(f_prime(x_f)) < 1:
		print(f"f(x) is locally convergent")

	print("\nSolving question 5 from section 1.3")
	error_mag()

	print("\nSolving question 1 from section 2.3")
	Source_error()



if __name__ == "__main__":
	main()
