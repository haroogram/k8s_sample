# Django 게시판 (k8s_sample)

Python/Django 기반 비회원·회원 게시판 프로젝트입니다.

## 기능

- **비회원 게시판** (`/guest/`): 로그인 없이 글 작성·수정·삭제 (선택 비밀번호)
- **회원 게시판** (`/board/`): 로그인 필수, 첨부파일 지원
- **회원가입/로그인/로그아웃** (`/accounts/`)
- **파일 업로드** `POST /upload/`: 회원 전용, 파일은 `/data`(또는 `MEDIA_ROOT`) 하위 저장

## 환경 변수

`.env.example`을 참고해 `.env`를 만들고, 다음 값을 설정하세요.

| 변수 | 설명 |
|------|------|
| APP_ENV | 실행 환경 (local, dev, prod) |
| APP_GREETING | 홈 화면 인사 문구 |
| DJANGO_DEBUG | True/False |
| DJANGO_ALLOWED_HOSTS | 쉼표 구분 허용 호스트 |
| DJANGO_CSRF_TRUSTED_ORIGINS | 쉼표 구분 (HTTPS 시) |
| DB_HOST, DB_PORT, DB_NAME, DB_USER | MariaDB 연결 정보 |
| DB_PASSWORD | DB 비밀번호 (시크릿) |
| DJANGO_SECRET_KEY | Django 시크릿 키 (시크릿) |

## 실행 방법

**개발 (runserver)**

```bash
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env    # 필요 시 .env 편집
python manage.py migrate
python manage.py runserver
```

**운영 (Gunicorn)**

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput   # 정적 파일 수집 (WhiteNoise 서빙용)
gunicorn config.wsgi:application -c gunicorn.conf.py
```

정적 파일은 WhiteNoise가 서빙합니다. 기본값: `0.0.0.0:8000` 바인드, 워커 2. 변경 시 환경변수 `GUNICORN_BIND`, `GUNICORN_WORKERS` 사용.
<!-- gunicorn <project>.wsgi:application --bind 0.0.0.0:8000 --workers 2 -->
MariaDB가 없으면 `USE_SQLITE=True` 등으로 SQLite 사용 가능.

## URL 구조

- `/livez` liveness (항상 200)
- `/readyz` readiness (DB 정상 200, 비정상 503)
- `/` 홈
- `/accounts/login/`, `/accounts/logout/`, `/accounts/signup/`
- `/guest/` 비회원 게시판 목록·글쓰기·상세·수정·삭제
- `/board/` 회원 게시판 목록·글쓰기·상세·수정·삭제
- `POST /upload/` 파일 업로드 (회원 전용)
