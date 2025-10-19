# addTask.py
from celery import Celery
import addTask_cython

app = Celery('addTask', broker='amqp://guest@localhost//')

@app.task
def add(x, y):
    """Tarea simple de suma"""
    return addTask_cython.add_optimized(x, y)

@app.task
def complex_task(x, y):
    """Tarea más compleja que aprovecha Cython"""
    return addTask_cython.complex_calculation(x, y)