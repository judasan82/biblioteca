import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))

# Cargar .env si existe
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'devkey')
    # Para MySQL, usar una URL como:
    # mysql+pymysql://USER:PASS@HOST:PORT/DBNAME
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(basedir, 'biblioteca.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
