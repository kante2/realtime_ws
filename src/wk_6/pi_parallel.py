#!/usr/bin/env python3
import time
import os
import argparse
import numpy as np

def estimate_num_points_in_circle(num_samples: int) -> int:
    """[워커 함수] (0,1)x(0,1) 사분면에서 난수 샘플로 원 안에 드는 점 개수 추정"""
    # 각 워커 프로세스/스레드마다 다른 시드 → 상관관계 최소화
    np.random.seed(None)
    # 디버그용: 어떤 PID/스레드가 몇 개를 처리했는지 보고 싶다면 주석 해제
    # print(f"samples:{num_samples}, pid:{os.getpid()}")

    xs = np.random.uniform(0.0, 1.0, num_samples)
    ys = np.random.uniform(0.0, 1.0, num_samples)
    inside = (xs * xs + ys * ys) <= 1.0
    return int(np.sum(inside))  # 사분원 안의 점 개수
    # (전체 원의 π는 사분원 비율 * 4 로 환산)

def build_pool(use_processes: bool, workers: int):
    """프로세스/스레드 중 선택해 Pool 생성"""
    if use_processes:
        print("Using Processes")
        from multiprocessing import Pool
    else:
        print("Using Threads")
        # multiprocessing.dummy는 스레드 기반 Pool
        from multiprocessing.dummy import Pool
    return Pool(processes=workers)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Insert num. of workers and process / thread.")
    parser.add_argument("--num_workers", type=int, default=4,
                        help="워커 개수 (예: 1, 2, 4, 8). 보통 물리 코어 수 권장.")
    parser.add_argument("--processes", action="store_true", default=False,
                        help="지정 시 멀티프로세스, 생략 시 멀티스레드")
    parser.add_argument("--total_samples", type=float, default=1e8,
                        help="총 샘플 개수 (float도 허용, 내부에서 int로 변환)")
    parser.add_argument("--blocks", type=int, default=None,
                        help="작업 블록 개수(기본: 워커 수). 더 쪼개고 싶으면 크게 설정")
    args = parser.parse_args()

    # 블록(태스크) 개수와 각 블록의 샘플 수
    num_parallel_blocks = args.blocks if args.blocks is not None else int(args.num_workers)
    total_samples = int(args.total_samples)
    samples_per_block = total_samples // num_parallel_blocks

    print(f"Allocate {samples_per_block} samples per block × {num_parallel_blocks} blocks "
          f"(workers={args.num_workers})")

    # 풀 생성
    pool = build_pool(args.processes, args.num_workers)

    # 병렬 수행
    start = time.time()
    try:
        # 각 블록마다 동일한 샘플 수를 배정해 map
        counts = pool.map(estimate_num_points_in_circle,
                          [samples_per_block] * num_parallel_blocks)
    finally:
        pool.close()
        pool.join()
    elapsed = time.time() - start
    print(f"{elapsed:.3f} secs")

    # π 추정 (사분원 비율 × 4)
    num_in_circle = int(np.sum(counts))
    pi_estimate = (num_in_circle / float(samples_per_block * num_parallel_blocks)) * 4.0
    print("Estimated PI", pi_estimate)
    print("PI", np.pi)




# 멀티 프로세스 python3 pi_parallel.py --processes --num_workers 4
# 멀티 스레드python3 pi_parallel.py --num_workers 4

