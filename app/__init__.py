from flask import Flask

from .config import Config
from .routes.stalls import stalls_bp


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    app.register_blueprint(stalls_bp)

    @app.get("/")
    def home():
        return {"message": "Soko Karatina API is running"}

    return app