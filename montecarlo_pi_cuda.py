# montecarlo_pi_cuda.py
import cupy as cp
import numpy as np
import math
import time

def evaluate_points_cuda(attempts):
    """
    Evaluar puntos usando GPU con CuPy
    Mucho más rápido que CPU para muchos intentos
    """
    # Generar puntos aleatorios en GPU
    x = cp.random.random(attempts, dtype=cp.float32)
    y = cp.random.random(attempts, dtype=cp.float32)
    
    # Calcular radio (todo en GPU)
    radius_squared = x * x + y * y
    
    # Contar puntos dentro del círculo unitario
    points_in_circle = cp.sum(radius_squared < 1.0)
    
    # Traer resultado a CPU
    return int(points_in_circle.get())

def evaluate_points_cpu(attempts):
    """Versión CPU para comparación"""
    points_in_circle = 0
    for i in range(attempts):
        x = np.random.random()
        y = np.random.random()
        radius = math.sqrt(x*x + y*y)
        if radius < 1:
            points_in_circle += 1
    return points_in_circle

def pi_calculus_gpu(attempts):
    """Cálculo de Pi usando GPU"""
    print(f"Calculando Pi con {attempts:,} intentos (GPU)")
    
    start_time = time.time()
    
    # Ejecutar en GPU
    points_in_circle = evaluate_points_cuda(attempts)
    
    # Calcular Pi
    pi_value = 4.0 * points_in_circle / attempts
    
    elapsed_time = time.time() - start_time
    
    error_percentage = abs(pi_value - math.pi) * 100 / math.pi
    
    print(f"  Puntos en círculo: {points_in_circle:,} de {attempts:,}")
    print(f"  Valor de π: {pi_value:.10f}")
    print(f"  π real:     {math.pi:.10f}")
    print(f"  Error: {error_percentage:.6f}%")
    print(f"  Tiempo GPU: {elapsed_time:.4f} segundos")
    
    return pi_value, elapsed_time

def pi_calculus_cpu(attempts):
    """Cálculo de Pi usando CPU para comparación"""
    print(f"Calculando Pi con {attempts:,} intentos (CPU)")
    
    start_time = time.time()
    points_in_circle = evaluate_points_cpu(attempts)
    pi_value = 4.0 * points_in_circle / attempts
    elapsed_time = time.time() - start_time
    
    error_percentage = abs(pi_value - math.pi) * 100 / math.pi
    
    print(f"  Valor de π: {pi_value:.10f}")
    print(f"  Error: {error_percentage:.6f}%")
    print(f"  Tiempo CPU: {elapsed_time:.4f} segundos")
    
    return pi_value, elapsed_time

if __name__ == "__main__":
    print("=== Monte Carlo Pi Estimation - GPU vs CPU ===\n")
    
    # Diferentes tamaños de prueba
    test_sizes = [100_000, 1_000_000, 10_000_000]
    
    for size in test_sizes:
        print(f"\n--- Prueba con {size:,} puntos ---")
        
        # GPU
        pi_gpu, time_gpu = pi_calculus_gpu(size)
        
        # CPU 
        if size <= 1_000_000:
            pi_cpu, time_cpu = pi_calculus_cpu(size)
            speedup = time_cpu / time_gpu
            print(f"  Speedup GPU: {speedup:.2f}x")
        
        print()