# 우분투 20.04 + NVIDIA GPU 런타임 (CUDA 11.8)
FROM nvidia/cuda:11.8.0-runtime-ubuntu20.04

ENV DEBIAN_FRONTEND=noninteractive \
    TZ=Asia/Seoul \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    PIP_NO_CACHE_DIR=1

# 필수 패키지 + Python3/pip
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-dev \
    build-essential git curl wget ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# python, pip 명령어를 python3, pip3로 연결
RUN ln -sf /usr/bin/python3 /usr/bin/python && \
    ln -sf /usr/bin/pip3 /usr/bin/pip

# 과제 요구: numpy, scipy (+ 유용한 툴 몇 개)
RUN pip install --upgrade pip && \
    pip install numpy scipy ipython jupyterlab matplotlib pandas tqdm

# 작업 디렉터리
WORKDIR /work

# 컨테이너 들어오면 GPU/파이썬 버전 확인 쉽게 하도록
CMD ["/bin/bash", "-lc", "echo '🔧 Python:' $(python --version); echo '🔧 Numpy:' $(python -c 'import numpy; print(numpy.__version__)'); echo '🔧 Scipy:' $(python -c 'import scipy; print(scipy.__version__)'); nvidia-smi || true; bash"]

