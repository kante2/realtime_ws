# race_with_lock.py
import multiprocessing

def work(accum_count, max_count, lock):
    for _ in range(max_count):
        with lock:                     # 크리티컬 섹션 보호
            accum_count.value += 1

if __name__ == "__main__":
    N, M = 4, 100_000
    expected = N * M

    accum_count = multiprocessing.Value('i', 0, lock=False)  # 값만 공유
    lock = multiprocessing.Lock()                             # 별도 락 공유

    procs = []
    for _ in range(N):
        p = multiprocessing.Process(target=work, args=(accum_count, M, lock))
        p.start()
        procs.append(p)
    for p in procs:
        p.join()

    print("Expected:", expected, "Real:", accum_count.value)
