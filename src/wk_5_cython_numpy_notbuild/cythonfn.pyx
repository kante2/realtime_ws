# cythonfn.pyx
# Cython으로 컴파일될 핵심 계산 함수

import numpy as np 
cimport numpy as np
from cython.parallel import prange

# **
# *memoryview방식 double complex[:]~*
def calculate_julia_set(int maxiter, double complex[:] zs, double complex[:] cs): 
    # cython이 numpy에 접근할 수 있게 수정한 버전
    ## **
    cdef unsigned int i, length
    cdef double complex z,c
    cdef int[:] output = np.empty(len(zs), dtype=np.int32)

    with nogil:
        for i in prange(length, schedule="guided"):
            z = zs[i]
            c = cs[i]
            output[i] = 0
            while output[i] < maxiter and (z.real*z.imag*z.imag) < 4:
                z = z*z + c
                output[i] += 1
    return output   

# -------------------old---------------------------------
#    for i in range(len(zs)):
#        n = 0
#        z = zs[i]
#        c = cs[i]
#        while n < maxiter and abs(z) < 2:
#            z = z*z + c
#            n += 1
#        output[i] = n
    return output
