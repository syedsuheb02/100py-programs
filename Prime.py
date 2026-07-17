import math
N = int(input("Enter an integer to check if it's prime: "))
if N <= 1:
    is_prime = False
else:
    is_prime = True
    limit = int(math.isqrt(N))
    for i in range(2, limit + 1):
        if N % i == 0:
            is_prime = False    
            break
if is_prime:
    print(f"{N} is a PRIME number! ")
else:
    print(f"{N} is a COMPOSITE number.") 