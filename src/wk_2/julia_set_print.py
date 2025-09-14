import time

def calculate_julia_set(maxiter, zs, cs):
    output = [0] * len(zs)      # 결과(픽셀별 반복횟수 n) 저장용 메모리 '미리' 확보
    for i in range(len(zs)):    # 각 픽셀에 해당하는 초기값 z0 = zs[i]
        n = 0
        z = zs[i]
        c = cs[i]               # 줄리아 집합은 보통 c가 ‘고정’이므로 cs[i]가 전부 같은 값
        while abs(z) < 2 and n < maxiter:
            z = z*z + c         # z_{k+1} = z_k^2 + c
            n += 1
        output[i] = n           # 탈출하기까지 반복된 횟수(색칠에 씀)
    return output


def build_julia_set(desired_width, max_iterations, x1,x2,y1,y2,c_real,c_imag):
    # 1) 화면에 그릴 복소평면의 영역 [x1, x2] × [y1, y2]를
    #    desired_width × desired_width 개의 격자로 쪼갠다.
    x_step = (x2 - x1) / desired_width
    y_step = (y1 - y2) / desired_width   # 음수: 위(y2) → 아래(y1)로 내려가게 함

    x, y = [], []
    ycoord = y2
    while ycoord > y1:
        y.append(ycoord)
        ycoord += y_step                 # y_step<0 이라 위에서 아래로 진행

    xcoord = x1
    while xcoord < x2:
        x.append(xcoord)
        xcoord += x_step

    # 2) 모든 격자점 (x, y)을 복소수 z0 = x + i y 로 만든다.
    #    줄리아는 c가 고정이므로, cs에는 같은 c를 픽셀 수만큼 복제.
    zs, cs = [], []
    for ycoord in y:
        for xcoord in x:
            zs.append(complex(xcoord, ycoord))
            cs.append(complex(c_real, c_imag))

    # 3) 각 픽셀의 탈출시간 n 계산 → 색으로 쓰기
    start_time = time.time()
    output = calculate_julia_set(max_iterations, zs, cs)
    end_time = time.time()
    secs = end_time - start_time
    # print(calculate_julia_set.__name__ + "took" + secs +"seconds")
    print(f"calculate_julia_set (build + compute) took {end_time - start_time:.6f} seconds")
    '''
    root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/wk_2# python3 calculate_julia_set.py 
    calculate_julia_set (build + compute) took 2.025551 seconds
    build_julia_set (build + compute) took 2.216648 seconds
    '''
    return output


# approach_1. print

if __name__ == '__main__':
    desired_width = 1000
    max_iterations = 300
    x1, x2, y1, y2 = -1.5, 1.5, -1.5, 1.5
    c_real, c_imag = -0.8, 0.156

    start_time = time.time()
    # output = calculate_julia_set(max_iterations, zs, cs)
    output = build_julia_set(desired_width, max_iterations, x1, x2, y1, y2, c_real, c_imag)
    end_time = time.time()

    secs = end_time - start_time
    # print(calculate_julia_set.__name__ + "took" + secs +"seconds")
    print(f"build_julia_set (build + compute) took {end_time - start_time:.6f} seconds")


'''
root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:~/realtime_ws/wk_2# python3 calculate_julia_set.py 
build_julia_set (build + compute) took 2.103360 seconds
'''
