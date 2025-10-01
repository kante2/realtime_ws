cd ~/realtime_ws/docker

# (1) 이미지 빌드 + 컨테이너 생성/기동
docker compose -f docker-compose.pc.yaml up -d --build

# (2) 상태 확인
docker ps -a   # realtime-data-pc 가 떠 있어야 함

# (3) 접속 (쉘 들어가기)
docker exec -it realtime-data-pc bash


