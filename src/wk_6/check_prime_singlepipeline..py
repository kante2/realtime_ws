import math
import time

def check_prime(n):
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    primes = []
    tl = time.time()
    number_range = range(10_000_0000, 10_100_0000)

    for possible_prime in number_range:
        if check_prime(possible_prime):
            primes.append(possible_prime)
    
    print("took", time.time() - tl, "seconds")
    print(len(primes), primes[:10], "...", primes[-10:])

'''
root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:/work/realtime_ws/src/wk_6# python3 check_prime_singlepipeline..py 
took 11.186543464660645 seconds
54208 [100000007, 100000037, 100000039, 100000049, 100000073, 100000081, 100000123, 100000127, 
100000193, 100000213] 
... [100999889, 100999897, 100999901, 100999903, 100999919, 100999939, 100999949, 100999979, 100999981, 100999993]
'''