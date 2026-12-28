from django.db import connection
from django.http import JsonResponse

from config import __version__


def healthz(request):
    """Liveness check for the docker healthcheck: the app and the database respond."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    return JsonResponse({"status": "ok", "version": __version__})
