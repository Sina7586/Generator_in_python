from itertools import count

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_generator(limit):
    for num in count(2):           # start counting from 2
        if num > limit:             # stop if we reach the limit
            break
        if is_prime(num):
            yield num               # produce the prime number

# Get input from user
n = int(input("Enter a number to list all prime numbers up to: "))

# Using the generator
print(f"Prime numbers from 2 to {n}:")
for prime in prime_generator(n):
    print(prime)

#Sina Afshar
#Github ---> @Sina7586
