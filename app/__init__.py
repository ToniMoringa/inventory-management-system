from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config["DEBUG"] = True

    from .routes import inventory_bp
    app.register_blueprint(inventory_bp)

    return app