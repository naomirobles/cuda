# setup.py
from setuptools import setup
from Cython.Build import cythonize

setup(
    ext_modules=cythonize("addTask_cython.pyx"),
    zip_safe=False,
)