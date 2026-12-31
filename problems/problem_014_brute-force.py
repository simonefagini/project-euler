# https://projecteuler.net/problem=14


# The following iterative sequence is defined for the set of positive integers:
# n > n/2 (n is even)
# n > 3n +1 (n is odd)

# Using the rule above and starting with 13 we generate the following sequence:

# 13 > 40 > 20 > 10 > 5 > 16 > 8 > 4 > 2 > 1 

# It can be seen that this sequence (starting at 13 and finishing at 1) contains 10 terms.
# Although it has not been proved yet (Collatz Problem), it is thought that all starting numbers finish at 1.
# Which starting number, under one million, produces the longest chain?
# NOTE: Once the chain starts the terms are allowed to go above one million.

# Just for info, not needed here
def make_chain(pos):
	chain = [pos]

	while pos > 1:
		if pos % 2 == 0:
			chain.append(pos//2)
		else:
			chain.append(3*pos+1)

		pos = chain[-1]

	return chain

def len_chain(pos):

	counter = 1

	while pos > 1:
		if pos % 2 == 0:
			pos = pos//2
		else:
			pos = 3*pos+1
		
		counter += 1

	return counter


upper_bound = 1000000
max_chain = 1
candidate = 1

for i in range(upper_bound-1,0,-1):

	#length = len(make_chain(i))
	length = len_chain(i)

	if length > max_chain:
		max_chain = length
		candidate = i


print(candidate)
