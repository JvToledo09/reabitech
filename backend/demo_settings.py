"""Configuração exclusiva da instância pública de demonstração."""
from .settings import *
from django.core.exceptions import ImproperlyConfigured

if DEBUG or DATABASES['default']['ENGINE'] != 'django.db.backends.postgresql' or not str(DATABASES['default']['NAME']).startswith('reabitech_demo'):
    raise ImproperlyConfigured('A demonstração exige DEBUG=False e PostgreSQL exclusivo reabitech_demo.')
EMAIL_BACKEND = 'django.core.mail.backends.dummy.EmailBackend'
EMAIL_HOST_USER = ''
EMAIL_HOST_PASSWORD = ''
SESSION_COOKIE_DOMAIN = None
CSRF_COOKIE_DOMAIN = None
