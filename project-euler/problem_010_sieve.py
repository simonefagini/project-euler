# https://projecteuler.net/problem=10

# The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17.
# Find the sum of all the primes below two million.

import math

def primeSum(cap):

	flags = [True] * cap
	flags[0] = False
	flags[1] = False

	for n in range(2, math.isqrt(cap) + 1):
		if flags[n]:
			# Start at n*n: everything before it is already crossed out
			# (only when n is prime)
			for k in range(n*n,cap,n):
				flags[k] = False
		

	total = 0
	for n in range(cap):
		if flags[n]:
			total += n

	return total

print(primeSum(2000000))
