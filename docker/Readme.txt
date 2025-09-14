## how to use /realtime_ws/docker 

## (1) 실행권한 주기
cd ~/realtime_ws/docker
chmod +x build.sh run.sh

## (2) 이미지 빌드 
./build.sh
#

## (3)컨테이너 실행 
./run.sh
-> 스크립트 상위 폴더(= ~/realtime_ws) 를 컨테이너의 /work 로 자동 마운트한다.


