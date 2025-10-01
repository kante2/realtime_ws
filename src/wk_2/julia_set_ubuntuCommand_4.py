
# 이걸로 해야함. ---- 1.2는 수업 필기임
# 1. docker run -it -v /~~/


# core1            core2
# 1초               2초

# real은 2초를씀 - WALL CLOCK
# user time은 3초를 씀, - CPU, SYSTEM 자원 이 처리하는 시간, OS에서 자원을 처리하는 시간
#  -> REAL보다 USER가 클 수 있다.

# -------------------------------------

# 2.major page faults - 이게 가장 중요,
# 데이터가 캐시에없으면 메모리로 내려가야함..
# 메이저는 ram에 필요한 데이터가 없을때
# page set  - 원하는 데이터 블록 통쨰로 가져오는데 그걸 page라고 하고, 사이즈는 예시가 4096이다. 

# page fault가 os상황에 따라 발생할 수 있다. -> 많은 시도를 한다면, 평균이 비슷해진다.

# 프로그램을 느리게하는 가장 큰 이유이다




# ----------------------------------


# python3 -m cProfile -s cumulative julia1.py



'''
root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:/work/realtime_ws/src/wk_2# python3 -m cProfile -s cumulative julia_set_print_1.py 
calculate_julia_set (build + compute) took 3.507725 seconds
build_julia_set (build + compute) took 3.789228 seconds
         28747825 function calls in 3.789 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    3.789    3.789 {built-in method builtins.exec}
        1    0.018    0.018    3.789    3.789 julia_set_print_1.py:1(<module>)
        1    0.200    0.200    3.772    3.772 julia_set_print_1.py:42(build_julia_set)
        1    2.446    2.446    3.508    3.508 julia_set_print_1.py:29(calculate_julia_set)
 26741808    1.062    0.000    1.062    0.000 {built-in method builtins.abs}
  2006004    0.064    0.000    0.064    0.000 {method 'append' of 'list' objects}
        2    0.000    0.000    0.000    0.000 {built-in method builtins.print}
        4    0.000    0.000    0.000    0.000 {built-in method time.time}
        2    0.000    0.000    0.000    0.000 {built-in method builtins.len}
        1    0.000    0.000    0.000    0.000 {method 'disable' of '_lsprof.Profiler' objects}


root@kante-ASUS-TUF-Gaming-A14-FA401UU-FA401UU:/work/realtime_ws/src/wk_2# 
'''