import os

from flask import Flask

from app.database.firebase_config import initialize_firebase


def create_app():
    app = Flask(__name__)

    # Configurações
    app.config['SECRET_KEY'] = 'dictum_secret_key_2024'
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static/uploads')

    # Inicializar Firebase
    initialize_firebase()

    # Criar pasta de uploads
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    # Registrar Blueprints
    from .routes.cadastro import cadastro_bp
    from .routes.historico import historico_bp
    from .routes.home import home_bp
    from .routes.login import login_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(historico_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(cadastro_bp)

    return app
