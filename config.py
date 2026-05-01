import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "cambiar-esta-clave")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URI",
        "mysql+pymysql://root:password6464@127.0.0.1:3306/flask_mvc_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
