# mapreduce_cuda.py
import cupy as cp
import numpy as np
import time
import operator
from functools import reduce

def simulate_workload_gpu(input_arrays):
    """
    Simular carga de trabajo en GPU
    Procesa múltiples arrays en paralelo
    """
    # Convertir a GPU
    gpu_arrays = [cp.array(arr, dtype=cp.float32) for arr in input_arrays]
    
    # Operación en GPU (suma de cada array)
    results = [cp.sum(arr).get() for arr in gpu_arrays]
    
    return results

def simulate_workload_cpu(input_data):
    """Versión CPU para comparación"""
    time.sleep(0.01)  # Simular trabajo
    return sum(input_data)

def mapreduce_gpu():
    """MapReduce usando GPU"""
    print("=== MapReduce con GPU (CuPy) ===\n")
    
    # Preparar datos
    data = list([a] * a for a in range(1000))
    
    start_time = time.time()
    
    # Map en GPU
    results = simulate_workload_gpu(data)
    
    # Reduce
    final_result = reduce(operator.add, results)
    
    gpu_time = time.time() - start_time
    
    print(f"GPU ejecutado en: {gpu_time:.3f}s")
    print(f"Resultado: {final_result}\n")
    
    return gpu_time, final_result

def mapreduce_cpu():
    """MapReduce usando CPU"""
    print("=== MapReduce con CPU (Python) ===\n")
    
    data = list([a] * a for a in range(1000))
    
    start_time = time.time()
    
    # Map y Reduce en CPU
    result = sum(map(simulate_workload_cpu, data))
    
    cpu_time = time.time() - start_time
    
    print(f"CPU ejecutado en: {cpu_time:.3f}s")
    print(f"Resultado: {result}\n")
    
    return cpu_time, result

if __name__ == '__main__':
    gpu_time, gpu_result = mapreduce_gpu()
    cpu_time, cpu_result = mapreduce_cpu()
    
    print(f"Speedup GPU: {cpu_time / gpu_time:.2f}x")
    print(f"Resultados coinciden: {gpu_result == cpu_result}")