# syntax=docker/dockerfile:1
FROM python:3.12-slim

# 파이썬 출력/버퍼링 설정
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 작업 디렉토리
WORKDIR /app

# (선택) 시스템 의존 패키지
# - psycopg2, pillow 등 쓰면 필요할 수 있음
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential pkg-config libmariadb-dev \
    && rm -rf /var/lib/apt/lists/*

# requirements 먼저 복사해서 캐시 활용
COPY requirements.txt /app/

RUN pip install --no-cache-dir -r requirements.txt

# 앱 소스 복사
COPY . /app/

# 정적 파일을 이미지 빌드 시 미리 생성
ENV DJANGO_SETTINGS_MODULE=config.settings
RUN python manage.py collectstatic --noinput

# 컨테이너 포트
EXPOSE 8000

# Gunicorn 실행
CMD ["gunicorn", "-c", "gunicorn.conf.py", "config.wsgi:application"]