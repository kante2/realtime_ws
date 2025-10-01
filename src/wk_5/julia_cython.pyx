# julia1_nocomment.py
# area of complex space to investigate
x1, x2, y1, y2 = -1.8, 1.8, -1.8, 1.8
c_real, c_imag = 0.8, 0.156

'''
how to use ::

kante@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:
~/realtime_ws/src/wk_5$ python3 -m timeit -n 5 -r 5 -s "import julia_cython as mod" "mod.build_julia_set(desired_width=1000, max_iterations=300)"
5 loops, best of 5: 427 msec per loop

'''


# 이녀석을 바꿀것이다. - 확장자를 .pyx로 바꿔준다.
def calculate_julia_set(maxiter, zs, cs):
    """Calculate output list using Julia update rule"""
    output = [0] * len(zs)
    for i in range(len(zs)):
        n = 0
        z = zs[i]
        c = cs[i]
        while abs(z) < 2 and n < maxiter:
            z = z * z + c
            n += 1
        output[i] = n
    return output

def build_julia_set(desired_width, max_iterations):
    """Create a list of complex coordinates (zs) and complex parameters (cs), build Julia set"""
    x_step = (x2 - x1) / desired_width
    y_step = (y1 - y2) / desired_width

    xs = []
    ys = []
    ycoord = y2
    while ycoord > y1:
        ys.append(ycoord)
        ycoord += y_step

    xcoord = x1
    while xcoord < x2:
        xs.append(xcoord)
        xcoord += x_step

    zs = []
    cs = []
    for ycoord in ys:
        for xcoord in xs:
            zs.append(complex(xcoord, ycoord))
            cs.append(complex(c_real, c_imag))

    output = calculate_julia_set(max_iterations, zs, cs)
    return output

if __name__ == "__main__":
    # example run
    build_julia_set(desired_width=2000, max_iterations=500)
