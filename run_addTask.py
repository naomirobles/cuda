# run_addTask.py
import addTask

if __name__ == '__main__':
    # Tarea simple
    result = addTask.add.delay(5, 5)
    print(f"Resultado suma: {result.get()}")
    
    # Tarea compleja
    result_complex = addTask.complex_task.delay(1000, 5000)
    print(f"Resultado complejo: {result_complex.get()}")