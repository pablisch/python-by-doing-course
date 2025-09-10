upper_range = 100

primes = []
for n in range(2, upper_range):
    isPrime = True
    for prime in primes:
        if n % prime == 0:
            isPrime = False
            break
    if isPrime:
        primes.append(n)

print(primes)

# NOTE that the above was my first attempt at the logic for finding prime numbers and I knew that there would be an easier way. In this case, it is Python's built in 'else' for 'for' loops as seen previously in else_in_for_loop_1.py

primes = []
for n in range(2, upper_range):
    for prime in primes:
        if n % prime == 0:
            break
    else:
        primes.append(n)

print(primes)

# Using else means there is no need for 'isPrime' as the else block with append primes if the inner for loop does not break