import time
import numpy as np

data_size = (640, 640)
zeros = np.zeros
zeros_like = np.zeros_like

# ---- roll(shift=±1, axis=0/1) 전용: out에 누적(+)= 합니다. ----
# 퀴즈
# 더빠른데 생기는문제 - 가독성이 떨어진다.
def custom_roll(src: np.ndarray, shift: int, axis: int, out: np.ndarray) -> None:
    """
    out += roll(src, shift, axis)  // 단, shift ∈ {-1, +1}, axis ∈ {0, 1}
    경계는 주기(periodic)로 처리.
    """
    if axis == 0:  # 행 방향
        if shift == +1:
            # 위에서 한 칸 올린 것(= north)
            out[1:,  :] += src[:-1,  :]
            out[0:1, :] += src[-1:,  :]   # wrap
        elif shift == -1:
            # 아래로 한 칸(= south)
            out[:-1, :] += src[1:,   :]
            out[-1:, :] += src[0:1,  :]
        else:
            raise ValueError("custom_roll only supports shift = ±1")
    elif axis == 1:  # 열 방향
        if shift == +1:
            # 오른쪽으로 한 칸(= east)
            out[:, 1: ] += src[:, :-1]
            out[:, 0:1] += src[:, -1: ]   # wrap
        elif shift == -1:
            # 왼쪽으로 한 칸(= west)
            out[:, :-1] += src[:, 1:  ]
            out[:, -1: ] += src[:, 0:1]
        else:
            raise ValueError("custom_roll only supports shift = ±1")
    else:
        raise ValueError("axis must be 0 or 1")

# ---- Laplacian을 in-place로 out에 구축 ----
# @profile
def diffusion_op(u_in: np.ndarray, u_out: np.ndarray) -> None:
    # 시작값을 u로 맞춰두고 -4*u 부터
    np.copyto(u_out, u_in)
    u_out *= -4.0

    # 이웃 누적 (periodic BC), np.roll 사용 대신 custom_roll
    custom_roll(u_in, +1, 0, u_out)  # north
    custom_roll(u_in, -1, 0, u_out)  # south
    custom_roll(u_in, +1, 1, u_out)  # east
    custom_roll(u_in, -1, 1, u_out)  # west

def diffusion(u_in: np.ndarray, u_out: np.ndarray, dt: float, D: float = 1.0) -> None:
    diffusion_op(u_in, u_out)
    u_out *= D * dt
    u_out += u_in

def dropInk(max_iter: int = 200, dt: float = 0.1, D: float = 1.0):
    u     = zeros(data_size, dtype=np.float64)
    u_new = zeros_like(u)

    # 초기 잉크(정사각형 패치)
    lo = int(data_size[0] * 0.4)
    hi = int(data_size[0] * 0.6)
    u[lo:hi, lo:hi] = 5e-3

    start = time.time()
    for _ in range(max_iter):
        diffusion(u, u_new, dt, D)
        u, u_new = u_new, u  # 버퍼 스왑
    end = time.time()
    return end - start, u

if __name__ == "__main__":
    t, u_final = dropInk(max_iter=200, dt=0.1, D=1.0)
    print(f"elapsed_sec={t:.6f}  sum={u_final.sum():.6e}  mean={u_final.mean():.6e}")

'''
kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/src/wk_4$ kernprof -l -v diffusion_custom.py 
elapsed_sec=0.289542  sum=8.192000e+01  mean=2.000000e-04
Wrote profile results to 'diffusion_custom.py.lprof'
Timer unit: 1e-06 s

Total time: 0.262585 s
File: diffusion_custom.py
Function: diffusion_op at line 42

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
    42                                           @profile
    43                                           def diffusion_op(u_in: np.ndarray, u_out: np.ndarray) -> None:
    44                                               # 시작값을 u로 맞춰두고 -4*u 부터
    45       200      35034.9    175.2     13.3      np.copyto(u_out, u_in)
    46       200      63366.5    316.8     24.1      u_out *= -4.0
    47                                           
    48                                               # 이웃 누적 (periodic BC), np.roll 사용 대신 custom_roll
    49       200      19405.5     97.0      7.4      custom_roll(u_in, +1, 0, u_out)  # north
    50       200      16490.1     82.5      6.3      custom_roll(u_in, -1, 0, u_out)  # south
    51       200      60536.9    302.7     23.1      custom_roll(u_in, +1, 1, u_out)  # east
    52       200      67751.3    338.8     25.8      custom_roll(u_in, -1, 1, u_out)  # west
'''

'''
kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/src/wk_4$ perf stat -e cycles,instructions,cache-references,cache-misses \
  python3 diffusion_custom.py
Traceback (most recent call last):
  File "/home/kante/realtime_ws/src/wk_4/diffusion_custom.py", line 42, in <module>
    @profile
NameError: name 'profile' is not defined

 Performance counter stats for 'python3 diffusion_custom.py':

       647,087,875      cycles                                                                
       652,756,304      instructions                     #    1.01  insn per cycle            
        29,207,238      cache-references                                                      
         5,651,546      cache-misses                     #   19.35% of all cache refs         

       0.143379566 seconds time elapsed

       0.106530000 seconds user
       0.036837000 seconds sys


'''