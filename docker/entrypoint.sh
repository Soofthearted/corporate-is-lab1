#!/bin/sh
# Runs on every start of the web container, then runs the command from CMD
set -e

python manage.py collectstatic --noinput
exec "$@"
