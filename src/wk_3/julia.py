import time

from functools import wraps

import matplotlib.pyplot as plt

import numpy as np

def timefn(fn):
    @wraps(fn)
    def measure_time(*args, **kwargs):
        time_1 = time.time()
        result = fn(*args, **kwargs)
        time_2 = time.time()
        print(f"@timefn : {fn.__name__} took {time_2 - time_1} seconds")
        return result
    return measure_time

#calculate_julia_set위에 @timefn을 넣어준다
@timefn
def calculate_julia_set (maxiter, zs, cs):
  """Calculate output list using Julia update rule"""
  output = [0] * len(zs)
  for i in range(len(zs)):
    n = 0
    z = zs[i]
    c = cs[i]
    while abs(z) < 2 and n < maxiter:
      z = z * z + c
      n += 1
    #end while
    output[i] = n
    #end for
  return output

def build_julia_set(desired_width, max_iterations):
  """Create a list of complex coordinates (zs) and complex parameters (cs), build Julia set"""
  x1, x2, y1, y2 = -1.5, 1.5, -1.5, 1.5
  c_real, c_imag = -0.8, 0.156
  x_step = (x2 - x1) / desired_width
  y_step = (y1 - y2) / desired_width
  x = []
  y = []
  ycoord = y2
  while ycoord > y1:
    y.append(ycoord)
    ycoord += y_step
  xcoord = x1
  while xcoord < x2:
    x.append(xcoord)
    xcoord += x_step
  zs = []
  cs = []
  for ycoord in y:
    for xcoord in x:
      zs.append(complex(xcoord, ycoord))
      cs.append(complex(c_real, c_imag))
  output = calculate_julia_set(max_iterations, zs, cs)
  return output


# approach_1. print

if __name__ == '__main__':

    output = build_julia_set(desired_width=1000, max_iterations=500)

    # x, y 리스트 길이에 맞춰 재구성해야 하므로 build에서 길이도 반환하게 살짝 수정 권장
    # (임시로는 build_julia_set 안에서 len(y), len(x)를 알 수 있게 수정)
    # 예: return output, len(y), len(x)

    #   output, h, w = build_julia_set(1000, 500)  # build가 (output, h, w) 반환하도록 수정
    #   img = np.array(output).reshape(h, w)        # 핵심!
    img = np.array(output).reshape(1000, 500)        # 핵심!

    plt.figure(figsize=(8, 8))
    plt.imshow(img, origin='upper', extent=[0, 1, 0, 1], cmap='inferno')
    plt.axis('equal')
    plt.show()

    dis.dis(Julia)
'''
root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/wk_2# python3 calculate_julia_set.py 
build_julia_set (build + compute) took 2.103360 seconds
'''