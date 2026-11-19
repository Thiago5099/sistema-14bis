"""
Configurações do Django para o projeto sistema_14bis.

Gerado pelo comando 'django-admin startproject' (Django 5.2.17).

Documentação sobre este arquivo:
https://docs.djangoproject.com/en/5.2/topics/settings/

Lista completa de configurações e seus valores:
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

# Path ajuda a montar caminhos de pastas e arquivos
from pathlib import Path

# config lê valores do arquivo .env (senha do banco, por exemplo)
from decouple import config


# ---------------------------------------------------------------------
# CAMINHO BASE
# ---------------------------------------------------------------------

# BASE_DIR é a pasta raiz do projeto (Projeto_Integrador).
# O caminho é calculado a partir deste arquivo, subindo duas pastas:
# sistema_14bis/ e depois a raiz. Assim funciona em qualquer computador.
# Uso: BASE_DIR / 'templates'
BASE_DIR = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------------
# SEGURANÇA
# Configurações de desenvolvimento, NÃO servem para produção.
# Checklist de deploy: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/
# ---------------------------------------------------------------------

# AVISO: em produção, a chave secreta precisa ficar em segredo.
# O Django usa ela para proteger sessões e cookies.
# Antes do deploy: gerar uma chave nova e mover para o .env.
SECRET_KEY = 'django-insecure-3*czqfeh0($uwa6ourlv4&=&e@#fm6g8c00!q!6cjm=bmiliq8'

# AVISO: em produção, DEBUG precisa ser False.
# True mostra páginas de erro detalhadas, o que é ótimo para desenvolver,
# mas expõe informações do sistema para qualquer pessoa.
DEBUG = True

# Endereços que podem acessar o site.
# Vazio + DEBUG = True: só funciona em localhost.
# No PythonAnywhere, coloque aqui o endereço do site.
ALLOWED_HOSTS = []


# ---------------------------------------------------------------------
# APPS INSTALADOS
# ---------------------------------------------------------------------

# Lista de "módulos" ativos no projeto.
# App que não está aqui é ignorado: o Django não cria as tabelas dele.
INSTALLED_APPS = [
    # Apps que já vêm com o Django
    'django.contrib.admin',          # painel administrativo (/admin)
    'django.contrib.auth',           # usuários, login e permissões
    'django.contrib.contenttypes',   # usado internamente pelo Django
    'django.contrib.sessions',       # mantém o usuário logado
    'django.contrib.messages',       # avisos na tela ("Salvo com sucesso!")
    'django.contrib.staticfiles',    # CSS, JavaScript e imagens
    'django_extensions',             # Extenções do django / python manage.py show_urls (rotas do sitema)

    # Apps do nosso projeto
    'usuarios',      # login, senha, perfil
    'alunos',        # cadastro de alunos
    'academico',     # cursos, disciplinas, turmas, ofertas
    'diario',        # aulas e presenças
    'professores',   # painel do professor
]


# ---------------------------------------------------------------------
# MIDDLEWARE
# ---------------------------------------------------------------------

# Middlewares são "filtros": todo pedido passa por eles antes de chegar
# na view, e toda resposta passa por eles na volta.
# Os padrões cuidam de segurança, sessão e identificação de quem está logado.
# Normalmente não precisa mexer.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',               # segurança geral
    'django.contrib.sessions.middleware.SessionMiddleware',        # sessões
    'django.middleware.common.CommonMiddleware',                   # ajustes comuns
    'django.middleware.csrf.CsrfViewMiddleware',                   # proteção contra CSRF (formulários)
    'django.contrib.auth.middleware.AuthenticationMiddleware',     # identifica o usuário logado
    'django.contrib.messages.middleware.MessageMiddleware',        # mensagens na tela
    'django.middleware.clickjacking.XFrameOptionsMiddleware',      # proteção contra clickjacking
]


# ---------------------------------------------------------------------
# URLS
# ---------------------------------------------------------------------

# Arquivo "mapa" dos endereços do site: sistema_14bis/urls.py
ROOT_URLCONF = 'sistema_14bis.urls'


# ---------------------------------------------------------------------
# TEMPLATES (arquivos HTML)
# ---------------------------------------------------------------------

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # Pastas extras onde o Django procura HTML.
        # Aqui: a pasta templates/ da raiz (base.html, includes etc.)
        'DIRS': [BASE_DIR / 'templates'],

        # True = procura também na pasta templates/ dentro de cada app
        'APP_DIRS': True,

        'OPTIONS': {
            # Deixam variáveis disponíveis em TODOS os templates
            'context_processors': [
                'django.template.context_processors.request',            # {{ request }}
                'django.contrib.auth.context_processors.auth',           # {{ user }}
                'django.contrib.messages.context_processors.messages',   # {{ messages }}
            ],
        },
    },
]


# ---------------------------------------------------------------------
# SERVIDOR
# ---------------------------------------------------------------------

# Liga o Django ao servidor web. Só importa na hora do deploy.
WSGI_APPLICATION = 'sistema_14bis.wsgi.application'


# ---------------------------------------------------------------------
# BANCO DE DADOS
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases
# ---------------------------------------------------------------------

# Os valores vêm do arquivo .env (que não vai para o GitHub).
# O conector PyMySQL é ativado no sistema_14bis/__init__.py.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',   # tipo do banco: MySQL
        'NAME': config('DB_NAME'),              # nome do banco (sistema_14bis)
        'USER': config('DB_USER'),              # usuário do MySQL
        'PASSWORD': config('DB_PASSWORD'),      # senha do MySQL
        'HOST': config('DB_HOST'),              # endereço do servidor (127.0.0.1)
        'PORT': config('DB_PORT'),              # porta (3307)
    }
}


# ---------------------------------------------------------------------
# VALIDAÇÃO DE SENHA
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators
# ---------------------------------------------------------------------

# Regras aplicadas quando alguém cria ou troca uma senha
AUTH_PASSWORD_VALIDATORS = [
    {
        # Não pode ser parecida com os dados do usuário (nome, e-mail)
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Mínimo de 8 caracteres
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Não pode ser uma senha muito comum (ex.: 12345678)
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Não pode ter só números
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ---------------------------------------------------------------------
# IDIOMA E HORÁRIO
# https://docs.djangoproject.com/en/5.2/topics/i18n/
# ---------------------------------------------------------------------

# Idioma do sistema (admin, mensagens de erro etc.)
LANGUAGE_CODE = 'pt-br'

# Fuso horário: horário de Brasília
TIME_ZONE = 'America/Sao_Paulo'

# Liga o sistema de tradução
USE_I18N = True

# O Django guarda as datas no banco em UTC e converte para o fuso acima
# ao mostrar. É o que deixa o horário das aulas (criado_em) correto.
USE_TZ = True


# ---------------------------------------------------------------------
# ARQUIVOS ESTÁTICOS (CSS, JavaScript, imagens)
# https://docs.djangoproject.com/en/5.2/howto/static-files/
# ---------------------------------------------------------------------

# Endereço pelo qual o navegador pede esses arquivos
STATIC_URL = 'static/'

# Pasta static/ da raiz, onde guardamos css/, js/ e img/
STATICFILES_DIRS = [BASE_DIR / 'static']

# Pasta static/ da raiz, onde guardamos css/, js/ e img/
STATICFILES_DIRS = [BASE_DIR / 'static']


# ---------------------------------------------------------------------
# E-MAIL
# https://docs.djangoproject.com/en/5.2/topics/email/#topic-email-configuration
# ---------------------------------------------------------------------

# Em desenvolvimento, os e-mails (como o de recuperação de senha)
# aparecem no TERMINAL em vez de serem enviados de verdade.
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


# Tipo padrão do id (chave primária) de todas as tabelas
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------------------------------------------------------------
# LOGIN
# ---------------------------------------------------------------------

# Para onde o Django manda quem tenta abrir uma página protegida
# sem estar logado. 'login' é o NOME de uma rota, que será criada
# no urls.py.
LOGIN_URL = 'login'

# Para onde vai o usuário logo depois de fazer login
LOGIN_REDIRECT_URL = '/diario/registrar-aula/'
