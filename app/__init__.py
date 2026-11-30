from flask import Flask

from .config import DATA_FILE, CALLOUT_FEE_KSH
from .doc import register_docs


def create_app():
    app = Flask(__name__)

    app.config["DATA_FILE"] = DATA_FILE
    app.config["CALLOUT_FEE_KSH"] = CALLOUT_FEE_KSH
    app.config["SECRET_KEY"] = __import__("os").getenv(
        "SECRET_KEY",
        "development-secret-change-me",
    )

    from .routes.sites import sites_bp
    from .routes.visits import visits_bp

    app.register_blueprint(sites_bp, url_prefix="/api")
    app.register_blueprint(visits_bp, url_prefix="/api")

    @app.get("/")
    def home():
        return {
            "message": "Dudu Mbali pest control API",
            "docs": "/api/docs",
        }

    register_docs(app)

    return app