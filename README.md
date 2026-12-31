# Python Studies

Didactic exercises in python3.

## Project Euler

Exercises from [Project Euler](https://projecteuler.net) and my bad implementation of the solutions, in [project-euler/](project-euler/).

### Usage

    cd project-euler
    python3 problem_001.py

Each file is standalone and prints its answer.

### Solutions

Some problems have more than one version, because the first idea that works is rarely the best one:

- **naive**: the most obvious approach. Correct, but slow. For problem 5 it only goes up to 10, since 20 would take thousands of years, and for problem 12 it stops at 100 divisors instead of 500.
- **brute force**: still tries everything, but with enough common sense to actually finish.
- **fast**, **lcm**, **sieve**: a smarter idea that skips most of the work.

For problem 7, **for loop** and **while loop** are two ways of writing the same search.

| Problem | Topic |
|---|---|
| [0](project-euler/problem_000.py) | Registration (sum of odd squares) |
| [1](project-euler/problem_001.py) | [Multiples of 3 or 5](https://projecteuler.net/problem=1) |
| [2](project-euler/problem_002.py) | [Even Fibonacci numbers](https://projecteuler.net/problem=2) |
| [3](project-euler/problem_003.py) | [Largest prime factor](https://projecteuler.net/problem=3) |
| [4](project-euler/problem_004.py) | [Largest palindrome product](https://projecteuler.net/problem=4) |
| 5 | [Smallest multiple](https://projecteuler.net/problem=5): [lcm](project-euler/problem_005.py), [brute force](project-euler/problem_005_brute-force.py), [naive](project-euler/problem_005_naive.py) |
| [6](project-euler/problem_006.py) | [Sum square difference](https://projecteuler.net/problem=6) |
| 7 | [10001st prime](https://projecteuler.net/problem=7): [for loop](project-euler/problem_007_for-loop.py), [while loop](project-euler/problem_007_while-loop.py) |
| [8](project-euler/problem_008.py) | [Largest product in a series](https://projecteuler.net/problem=8) |
| [9](project-euler/problem_009.py) | [Special Pythagorean triplet](https://projecteuler.net/problem=9) |
| 10 | [Summation of primes](https://projecteuler.net/problem=10): [trial division](project-euler/problem_010.py), [sieve](project-euler/problem_010_sieve.py) |
| [11](project-euler/problem_011.py) | [Largest product in a grid](https://projecteuler.net/problem=11) |
| 12 | [Highly divisible triangular number](https://projecteuler.net/problem=12): [fast](project-euler/problem_012.py), [naive](project-euler/problem_012_naive.py) |
| [13](project-euler/problem_013.py) | [Large sum](https://projecteuler.net/problem=13) |
| 14 | [Longest Collatz sequence](https://projecteuler.net/problem=14): [fast](project-euler/problem_014.py), [brute force](project-euler/problem_014_brute-force.py) |

## License

MIT, see [LICENSE](LICENSE).
