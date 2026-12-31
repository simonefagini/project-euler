# https://projecteuler.net/problem=13

# Work out the first ten digits of the sum of the following one-hundred 50 digit numbers.
# [013_numbers.txt]


total = 0

with open("013_numbers.txt") as f:
    for line in f:   
        total += int(line)

print(str(total)[:10])