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

lengths = {1: 1}	# number: length of its chain
upper_bound = 1000000
longest = 1
candidate = 1

def len_chain(pos):
	start = pos
	counter = 0

	# Walk until we meet a number we already know
	while pos not in lengths:
		if pos % 2 == 0:
			pos = pos//2
		else:
			pos = 3*pos+1
		counter += 1

	total = counter + lengths[pos]
	lengths[start] = total
	return total


# Going up, every number below i is already saved
for i in range(2,upper_bound):

	chain_length = len_chain(i)

	if chain_length > longest:
		longest = chain_length
		candidate = i

print(candidate)
