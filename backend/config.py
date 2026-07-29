import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

db_url = os.environ.get('DATABASE_URL')
if not db_url or db_url == 'sqlite:///database/tourism.db':
    db_path = os.path.join(BASE_DIR, 'database', 'tourism.db')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.abspath(db_path)
else:
    SQLALCHEMY_DATABASE_URI = db_url

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev_secret_key_129381')
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI
    SQLALCHEMY_TRACK_MODIFICATIONS = False
