from pathlib import Path

import os
import sys
from dotenv import load_dotenv
from corsheaders.defaults import default_headers



# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
STATICFILES_DIR = os.path.join(BASE_DIR, "config", "static", "assets")
STATICROOT_DIR  = os.path.join(BASE_DIR, "config", "static", "staticroot")
MEDIA_DIR       = os.path.join(BASE_DIR, "config", "static", "media")
TEMPLATES_DIR   = os.path.join(BASE_DIR, "config", "static", "templates")
APPS_DIR        = str(os.path.join(BASE_DIR, 'apps'))

sys.path.insert(0, APPS_DIR)

load_dotenv(os.path.join(BASE_DIR, ".env"))

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = str(os.getenv("SECRET_KEY"))

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = bool(os.getenv("DEBUG"))

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0,1",
]


# Application definition
DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

THIRD_APPS = [
    'corsheaders',
]

PROJECT_APPS = [
    # '',
]

INSTALLED_APPS = DJANGO_APPS + THIRD_APPS + PROJECT_APPS

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    # TODO: Não deixar de ativar, quando possível, o CORSHEADERS
    # 'corsheaders,middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [TEMPLATES_DIR, ],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, str(os.getenv("NAME_DB"))),

        # For PostgreSQL
        # 'NAME':     str(os.getenv("NAME_DB")),
        # 'USER':     str(os.getenv("USER_DB")),
        # 'PASSWORD': str(os.getenv("PSWD_DB")),
        # 'HOST':     str(os.getenv("HOST_DB")),
        # 'PORT':     str(os.getenv("PORT_DB")),
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [STATICFILES_DIR, ]
STATIC_ROOT = STATICROOT_DIR

MEDIA_URL = '/media/'
MEDIA_ROOT = MEDIA_DIR


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Configuração de email
EMAIL_HOST          = str(os.getenv("EMAIL_HOST"))
EMAIL_HOST_USER     = str(os.getenv("EMAIL_HOST_USER"))
EMAIL_HOST_PASSWORD = str(os.getenv("EMAIL_HOST_PSWD"))
EMAIL_PORT          = str(os.getenv("EMAIL_PORT"))
DEFAULT_FROM_EMAIL  = str(os.getenv("DEFAULT_FROM_EMAIL"))
SERVER_EMAIL        = DEFAULT_FROM_EMAIL
EMAIL_USE_TLS       = bool(os.getenv("EMAIL_USE_TLE"))


# CORS Config
CORS_ALLOW_HEADERS = list(default_headers) + [
    'X-Register',
]
CORS_CONFIG_ALLOW_ALL = True
CORS_ALLOW_CREDENTIALS = False
CORS_ORIGIN_WHITELIST = ["https://meusite.com", ]

if not DEBUG:
    SECURE_SSL_REDIRECT = True
    ADMINS = [(os.getenv("SUPER_USER"), os.getenv("EMAIL"))]
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
