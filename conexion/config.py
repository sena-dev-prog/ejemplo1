from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DB_NAME = "prueba"
# DB_USER = "prueba"
# DB_PASS = "prueba"
# DB_HOST = "localhost:3306"
#DB_URL = f"mysql+pymysql://root:zFtBcyIKPGjwqcxYAuRvSSVCtYaZQNal@nozomi.proxy.rlwy.net:38890/railway"

DB_NAME = "railway"
DB_USER = "root"
DB_PASS = "zFtBcyIKPGjwqcxYAuRvSSVCtYaZQNal"
DB_HOST = "nozomi.proxy.rlwy.net:38890"

app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
