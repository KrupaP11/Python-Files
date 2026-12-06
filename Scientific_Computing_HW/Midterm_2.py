from math import log as ln

f = lambda x: x**2 * ln(x)

def trap(f, a, b, m):

	h = (b - a) / m

	total = 0

	for i in range(1, m):
		total += f(a + i * h)

	ans = h * (1/2 * f(a) + 1/2 * f(b) + total) 

	return ans

a, b = 1, 5
m = 16

ans = trap(f, a, b, m)

print(ans)