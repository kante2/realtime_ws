# cythonfn.pyx
# Cython으로 컴파일될 핵심 계산 함수

def calculate_julia_set(int maxiter, zs, cs):
    """
    Pure-Python 로직을 Cython으로 옮긴 버전.
    zs, cs: 복소수 리스트(같은 길이)
    반환: 각 점의 반복 횟수 리스트
    """
    cdef unsigned int i, n
    cdef double complex z, c
    
    output = [0] * len(zs)
    for i in range(len(zs)):
        n = 0
        z = zs[i]
        c = cs[i]
        while n < maxiter and abs(z) < 2:
            z = z*z + c
            n += 1
        output[i] = n
    return output
