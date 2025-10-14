# race_no_lock.py
import multiprocessing
import time

def work(accum_count, max_count):
    for _ in range(max_count):
        # read-modify-write(+=)는 원자적이지 않음 → 레이스 발생!
        accum_count.value += 1

if __name__ == "__main__":
    NUM_PROCESSES = 4
    MAX_COUNT_PER_PROCESS = 100_000
    total_expected_count = NUM_PROCESSES * MAX_COUNT_PER_PROCESS

    # 공유 정수 (i: signed int). 기본적으로 lock=True 지만,
    # 의도적으로 경쟁을 보여주려면 get_lock()을 쓰지 않거나 lock=False로 생성하기도 함.
    accum_count = multiprocessing.Value('i', 0, lock=False)

    procs = []
    for _ in range(NUM_PROCESSES):
        p = multiprocessing.Process(target=work,
                                    args=(accum_count, MAX_COUNT_PER_PROCESS))
        p.start()
        procs.append(p)

    for p in procs:
        p.join()

    print("Expected count {}".format(total_expected_count))
    print("Real count {}".format(accum_count.value))
