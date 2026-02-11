from flask import Flask 
from .testing import testing_bp
from .envelopes import envelopes_bp

def create_app():
    app = Flask(__name__)

    app.register_blueprint(testing_bp)
    app.register_blueprint(envelopes_bp)
    return app