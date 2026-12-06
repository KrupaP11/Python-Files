import numpy as np

# Question one: 
#	Interpolate a data using straight line, parabola, and cubic

def population():

	x = [1960, 1970, 1990, 2000]

	y = [3039585530, 3707475887, 5281653820, 6079603571]

	def straight_line(x, y, c):

		# Do straight line through the 1970 and 1990

		return y[1] * (c - x[2])/(x[1]-x[2]) + y[2] * (c - x[1])/(x[2]-x[1])

	def parabola(x, y, c):

		# Do a parabola from 1960, 1970, 1990

		return y[0] * ( (c - x[1])*(c - x[2]) ) / ( (x[0]-x[1])*(x[0]-x[2]) ) 
		+ y[1] * ( (c - x[0])*(c - x[2]) ) / ( (x[1]-x[0])*(x[1]-x[2]) ) 
		+ y[2] * ( (c - x[0])*(c - x[1]) ) / ( (x[2]-x[1])*(x[2]-x[0]) ) 

	def cubic(x, y, c):

		# Do all of the points

		return y[0] * ( (c - x[1])*(c - x[2])*(c - x[3]) ) / ( (x[0]-x[1])*(x[0]-x[2]) *(x[0]-x[3]) )
		+ y[1] * ( (c - x[0])*(c - x[2]) * (c - x[3]) ) / ( (x[1]-x[0])*(x[1]-x[2]) * (x[1]-x[3]) )
		+ y[2] * ( (c - x[0])*(c - x[1]) * (c - x[3]) ) / ( (x[2]-x[1])*(x[2]-x[0])* (x[2]-x[3]) ) 
		+ y[3] * ( (c - x[0])*(c - x[1]) * (c - x[2]) ) / ( (x[3]-x[0])*(x[3]-x[1])* (x[3]-x[2]) )


	y_sl = straight_line(x, y, c=1980)
	print(f"The straight line approximation for x = 1980 is: {y_sl}")


	y_p = parabola(x, y, c=1980)
	print(f"The parabolic approximation for x = 1980 is: {y_p}")


	y_c = cubic(x, y, c=1980)
	print(f"The cubic approximation for x = 1980 is: {y_c}")

	return


# Question 3:
#   Write a function that takes data points (x, y) and a value x0,
#   and returns y0, the value of the interpolating polynomial at x0

def question3():

	def polyinterp(x, y, x0):
	
		n = len(x)
		y0 = 0
	
		for i in range(n):
			# Build L_i(x0): multiply (x0 - x[j]) / (x[i] - x[j]) for every j except i
			L = 1
			for j in range(n):
				if j != i:
				L = L * (x0 - x[j]) / (x[i] - x[j])
	
			# Add y[i] * L_i(x0) to the total
			y0 = y0 + y[i] * L

		return y0
	# Test 1: hand problem 1(a), points (0,1), (2,3), (3,0)
	# We found P(x) = (-4x^2 + 11x + 3)/3, so P(1) should be 10/3
	y0 = polyinterp([0, 2, 3], [1, 3, 0], 1)
	print(f"Test 1: P(1) = {y0}   (expected 10/3 = 3.3333...)")
	
	# Test 2: CO2 data, estimate 1950
	# We found 316 ppm by hand
	y0 = polyinterp([1800, 1850, 1900, 2000], [280, 283, 291, 370], 1950)
	print(f"Test 2: CO2 in 1950 = {y0}   (expected 316)")

	return 


def main():

	print("Question one will solve sraight line, parabolic and cubic approximation of the same data")
	population()

	print("\nQuestion three: general interpolating polynomial")
	question3()


if __name__ == "__main__":
	main()

