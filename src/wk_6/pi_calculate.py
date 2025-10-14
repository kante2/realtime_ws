import time
import numpy as np


def estimate_num_points_in_circle(num_samples: int) -> int:
    # (0,1)×(0,1) 사분면에서 난수 생성
    np.random.seed()  # 워커별 시드 (단일 프로세스면 매 실행마다 다른 시드)
    xs = np.random.uniform(0.0, 1.0, num_samples)
    ys = np.random.uniform(0.0, 1.0, num_samples)
    quarter_unit_circle = (xs * xs + ys * ys) <= 1.0
    num_trials_in_quarter_unit_circle = np.sum(quarter_unit_circle)
    return int(num_trials_in_quarter_unit_circle)


if __name__ == "__main__":
    num_samples_in_total = int(1e8)  # 1e8 샘플
    print("Allocate {} samples per worker".format(num_samples_in_total))

    start_time = time.time()
    num_in_circle = estimate_num_points_in_circle(num_samples_in_total)
    elapsed = time.time() - start_time
    print("{:.3f} secs".format(elapsed))

    pi_estimate = float(num_in_circle) / num_samples_in_total * 4.0
    print("Estimated PI", pi_estimate)
    print("PI", np.pi)

"""
Allocate 100000000 samples per worker
2.118 secs
Estimated PI 3.14167884
PI 3.141592653589793
"""