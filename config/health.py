"""
Kubernetes liveness/readiness probes.
- GET /livez  → 200 (process alive)
- GET /readyz → 200 if DB OK, 503 if DB unavailable
"""
from django.http import HttpResponse
from django.db import connection


def livez(request):
    """Liveness: always 200 if the process is running."""
    if request.method != 'GET':
        return HttpResponse(status=405)
    return HttpResponse(status=200)


def readyz(request):
    """Readiness: 200 if DB is reachable, 503 otherwise."""
    if request.method != 'GET':
        return HttpResponse(status=405)
    try:
        connection.ensure_connection()
        return HttpResponse(status=200)
    except Exception:
        return HttpResponse(status=503)
