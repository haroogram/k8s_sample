"""
Gunicorn config for production / container.
Usage: gunicorn config.wsgi:application -c gunicorn.conf.py
"""
import os

bind = os.environ.get("GUNICORN_BIND", "0.0.0.0:8000")
workers = int(os.environ.get("GUNICORN_WORKERS", "2"))
worker_class = "sync"
worker_tmp_dir = "/dev/shm"  # optional: use tmpfs in containers
timeout = 30
keepalive = 2
