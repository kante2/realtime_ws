cd ~/realtime_ws/src/wk_5$ 

python3 julia_cython.py 


.pyx은 작성
setup.py는 변환하고 컴파일한다.
.so는 결과물이다

호출코드 - 일반 파이썬 스크립트가 모듈처럼 사용하게 된다.

cython -a cythonfn.pyx