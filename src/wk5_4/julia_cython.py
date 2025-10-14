# julia_cython.py
# 좌표 생성 + Cython 함수 호출 래퍼

# from cythonfn import calculate_julia_set  # ← 컴파일된 모듈에서 import
import cythonfn
import time
import numpy as np

# area of complex space to investigate
x1, x2, y1, y2 = -1.8, 1.8, -1.8, 1.8
c_real, c_imag = 0.8, 0.156

def build_julia_set(desired_width: int, max_iterations: int):
    """Create zs/cs lists and compute Julia set"""
    x_step = (x2 - x1) / desired_width
    y_step = (y1 - y2) / desired_width

    xs, ys = [], []
    ycoord = y2
    while ycoord > y1:
        ys.append(ycoord)
        ycoord += y_step

    xcoord = x1
    while xcoord < x2:
        xs.append(xcoord)
        xcoord += x_step

    zs, cs = [], []
    for y in ys:
        for x in xs:
            zs.append(complex(x, y))
            cs.append(complex(c_real, c_imag))
    zs = np.asarray(zs)
    cs = np.asarray(cs)

    return cythonfn.calculate_julia_set(max_iterations, zs, cs)

if __name__ == "__main__":
    # 간단 실행
    t0 = time.time()
    out = build_julia_set(desired_width=2000, max_iterations=500)
    dt = time.time() - t0
    print(f"elapsed={dt:.3f}s, points={len(out)}, first5={out[:5]}")
    
'''
kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/src/wk5_4$ python3 julia_cython.py 
elapsed=0.998s, points=4000000, first5=<MemoryView of 'ndarray' object>


'''