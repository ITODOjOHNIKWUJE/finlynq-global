from flask import Flask
from . import models
from .routes import register_routes


def create_app():
    app = Flask(__name__)
    app.config.from_mapping({
        'JWT_SECRET_KEY': 'dev-secret',
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///finlynq.db',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False
    })
    models.init_db(app)
    register_routes(app)
    return app

if __name__ == '__main__':
    create_app().run(debug=True)
