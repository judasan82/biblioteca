from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object('config.Config')
    db.init_app(app)
    migrate.init_app(app, db)

    from .controllers import register_blueprints
    register_blueprints(app)

    with app.app_context():
        # No ejecutar create_all cuando se usan migraciones en producción;
        # aquí es conveniente para entorno de desarrollo rápido.
        db.create_all()

    return app
