#!/usr/bin/env python3
import math
import time
import multiprocessing
from multiprocessing import Pool  # (슬라이드 상에 있으나 여기선 사용하지 않음)
import argparse

FLAG_LAST_DATA = b"FLAG_LAST_DATA"
FLAG_WORKER_FIN = b"FLAG_WORKER_DONE"

def check_prime(candidate_queue, definite_queue):
    while True:
        n = candidate_queue.get()  # (3)
        if n == FLAG_LAST_DATA:
            definite_queue.put(FLAG_WORKER_FIN)
            break
        else:
            if n % 2 == 0:
                continue
            for i in range(3, int(math.sqrt(n)) + 1, 2):
                if n % i == 0:
                    break
            else:
                definite_queue.put(n)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Insert num. of processes.')
    parser.add_argument('--num_workers', type=int, default=4,
                        help='Number of workers e.g. 1, 2, 4, 8')
    args = parser.parse_args()
    print(args)

    manager = multiprocessing.Manager()            # (1)
    candidate_queue = manager.Queue()
    definite_queue = manager.Queue()

    primes = []
    for _ in range(args.num_workers):              # (2)
        p = multiprocessing.Process(target=check_prime,
                                    args=(candidate_queue, definite_queue))
        p.start()

    t1 = time.time()
    number_range = range(100000000, 101000000)     # C (슬라이드 동일)
    for candidate_prime in number_range:
        candidate_queue.put(candidate_prime)
    print("ALL NUMBERS ARE ADDED TO THE QUEUE.")

    # Put kill condition (poison pill) to stop the workers (processes)
    for _ in range(args.num_workers):
        candidate_queue.put(FLAG_LAST_DATA)

    print("NOW WAITING FOR RESULTS...")
    cnt_fin_workers = 0                            # (5)
    while True:
        # Get prime numbers from shared queue.
        new_prime = definite_queue.get()
        if new_prime == FLAG_WORKER_FIN:
            print("WORKER {} HAS JUST FINISHED".format(cnt_fin_workers))
            cnt_fin_workers += 1
            if cnt_fin_workers == args.num_workers:
                break
        else:
            primes.append(new_prime)

    assert cnt_fin_workers == args.num_workers
    print("Took:", time.time() - t1)
    print(len(primes), primes[:10], primes[-10:])


'''
root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:/work/realtime_ws/src/wk_6# python3 check_prime_multi.py --num_workers 4
Namespace(num_workers=4)
ALL NUMBERS ARE ADDED TO THE QUEUE.
NOW WAITING FOR RESULTS...
WORKER 0 HAS JUST FINISHED
WORKER 1 HAS JUST FINISHED
WORKER 2 HAS JUST FINISHED
WORKER 3 HAS JUST FINISHED
Took: 35.13218808174133
54208 [100000007, 100000037, 100000039, 100000049, 100000073, 100000081, 100000123, 100000127, 100000193, 100000213] [100999889, 100999897, 100999901, 100999903, 100999919, 100999939, 100999949, 100999979, 100999981, 100999993]

worker를 증가하였는데, process time가 증가하는 이유?
-> 해당 코드는 멀티프로세스를 하기에, "충분히 무겁지 않다." . 그렇기에 오히려 멀티 프로세스를 처리하는데, 더 오랜 시간이 걸리게 된것,

그렇기에 일부로 check_prime 함수를 무겁게 만들어서, 멀티프로세스가 더 빠르게 처리되는지 확인해본다.

'''