from .base import *  # noqa: F401,F403

# The real password hasher is slow on purpose. In tests that only wastes time
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
