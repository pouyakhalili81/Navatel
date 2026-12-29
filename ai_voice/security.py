from cryptography.fernet import Fernet
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


def get_fernet():

    key = getattr(settings, "AI_VOICE_FERNET_KEY", None)

    if not key:
        raise ImproperlyConfigured(
            "AI_VOICE_FERNET_KEY is not configured in settings.py"
        )

    if isinstance(key, str):
        key = key.encode()

    return Fernet(key)


def encrypt_secret(value):

    if not value:
        return ""

    fernet = get_fernet()

    return fernet.encrypt(value.encode()).decode()


def decrypt_secret(value):

    if not value:
        return ""

    fernet = get_fernet()

    return fernet.decrypt(value.encode()).decode()