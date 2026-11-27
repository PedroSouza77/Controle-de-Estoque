from flask import Flask
from app.config import Config
from app.extensions import db
from app.routes import rotas
from app import models

def criar_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(rotas)

    with app.app_context():
        db.create_all()

    return app