from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.routes.healthcheck import healthcheck_bp

# Criamos a instância do SQLAlchemy fora da factory
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    # Configuração do banco SQLite (arquivo db.sqlite na raiz do projeto)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa o banco na aplicação
    db.init_app(app)

    # Registra as rotas (blueprints)
    app.register_blueprint(healthcheck_bp)

    return app
