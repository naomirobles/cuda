# addTask_cython.pyx
cimport cython

@cython.cfunc
cpdef long add_optimized(long x, long y):
    """Suma optimizada con Cython"""
    return x + y

cpdef double complex_calculation(long x, long y):
    """Cálculo más complejo que justifica Cython"""
    cdef long i
    cdef double result = 0.0
    
    for i in range(x, x + y):
        result += i * 0.5
    
    return result