import time
import numpy as np

data_size = (640, 640)
zeros = np.zeros
zeros_like = np.zeros_like  # ← 추가

# 실행방법 kernprof -l -v diffusion_inplace.py
# @profile
def diffusion_op(u_in: np.ndarray, u_out: np.ndarray) -> None:
    np.copyto(u_out, u_in)
    u_out *= -4.0
    u_out += np.roll(u_in, +1, axis=0)
    u_out += np.roll(u_in, -1, axis=0)
    u_out += np.roll(u_in, +1, axis=1)
    u_out += np.roll(u_in, -1, axis=1)

def diffusion(u_in: np.ndarray, u_out: np.ndarray, dt: float, D: float = 1.0) -> None:
    diffusion_op(u_in, u_out)
    u_out *= D * dt
    u_out += u_in

def dropInk(max_iter: int = 100, dt: float = 0.1, D: float = 1.0):
    u     = zeros(data_size, dtype=np.float64)
    u_new = zeros_like(u)  # 이제 정상 동작

    ink_low  = int(data_size[0] * 0.4)
    ink_high = int(data_size[0] * 0.6)
    u[ink_low:ink_high, ink_low:ink_high] = 5e-3

    start = time.time()
    for _ in range(max_iter):
        diffusion(u, u_new, dt, D)
        u, u_new = u_new, u
    end = time.time()

    return end - start, u

if __name__ == "__main__":
    t, u_final = dropInk(max_iter=200, dt=0.1, D=1.0)
    print(f"elapsed_sec={t:.6f}  sum={u_final.sum():.6e}  mean={u_final.mean():.6e}")

'''
kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/src/wk_4$ kernprof -l -v diffusion_inplace.py
elapsed_sec=0.506334  sum=8.192000e+01  mean=2.000000e-04
Wrote profile results to 'diffusion_inplace.py.lprof'
Timer unit: 1e-06 s

Total time: 0.479292 s
File: diffusion_inplace.py
Function: diffusion_op at line 8

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
     8                                           @profile
     9                                           def diffusion_op(u_in: np.ndarray, u_out: np.ndarray) -> None:
    10       200      33471.6    167.4      7.0      np.copyto(u_out, u_in)
    11       200      61291.8    306.5     12.8      u_out *= -4.0
    12       200     184919.9    924.6     38.6      u_out += np.roll(u_in, +1, axis=0)
    13       200     102615.3    513.1     21.4      u_out += np.roll(u_in, -1, axis=0)
    14       200      53636.0    268.2     11.2      u_out += np.roll(u_in, +1, axis=1)
    15       200      43357.5    216.8      9.0      u_out += np.roll(u_in, -1, axis=1)

'''

'''
kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:
~/realtime_ws/src/wk_4$ perf stat -e cycles,instructions,cache-references,cache-misses   
python3 diffusion_inplace.py
elapsed_sec=0.424048  sum=8.192000e+01  mean=2.000000e-04

 Performance counter stats for 'python3 diffusion_inplace.py':

     2,382,496,859      cycles                                                                
     1,192,113,518      instructions                     #    0.50  insn per cycle            
       435,217,087      cache-references                                                      
        47,615,842      cache-misses                     #   10.94% of all cache refs         

       0.523763868 seconds time elapsed

       0.488350000 seconds user
       0.035025000 seconds sys
'''