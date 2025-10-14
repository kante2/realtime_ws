cython with numpy

zs, cs은 넘파이 배열이다. 넘파이를 받기 위해서느 메모리뷰를 이용한다.
넘파이는 데이터의 locality를 유지시켜준다.


cd /home/kante/realtime_ws/src/wk5_4
python3 setup.py build_ext --inplace
ls -l cythonfn*.so


----------------------------------------------------


cython -a cythonfn.pyx 


