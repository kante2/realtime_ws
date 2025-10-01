# cythonfn.pyx
# Cython으로 컴파일될 핵심 계산 함수
import numpy as np
cimport numpy as np 

def calculate_julia_set(int maxiter, double complex[:] zs, double complex[:] cs):

    cdef unsigned int i, n
    cdef double complex z, c
    cdef int[:] output = np.empty(len(zs), dtype=np.int32)

    for i in range(len(zs)):
        n = 0
        z = zs[i]
        c = cs[i]
        while n < maxiter and abs(z.real*z.real+z.imag*z.imag) < 4:
            z = z*z + c
            n += 1
        output[i] = n
    return output
