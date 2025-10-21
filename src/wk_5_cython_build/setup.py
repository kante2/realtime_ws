# setup.py
from setuptools import setup
from Cython.Build import cythonize

setup(
    ext_modules=cythonize(
        "cythonfn.pyx",
        compiler_directives={"language_level": "3"},
        annotate=True,   # 선택: cythonfn.html 생성(최적화 리포트)
    )
)
