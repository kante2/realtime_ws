# 1.실행
# setup.py 파일을 실행하여, 컴파일 및 빌드과정을 시작한다.
# julia_cython.py는 실행코드임,

python setup.py build_ext --inplace


# 1.결과
cythonfn.c 파일이 생성
-> 이를 c컴파일러를 통해 cythonfn.c파일이 컴파일 되고 최종적으로 플랫폼에 맞는 확장 모듈 파일이 생성된다.
.so파일이 성공적으로 생성


# 2.확정 모듈 import
생성된 .so파일을 import 하여 사용할 수있다.
# julia_cython.py 파일 내용 중
from cythonfn import calculate_julia_set  
   # ← 컴파일된 모듈에서 import