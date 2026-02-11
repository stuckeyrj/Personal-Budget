from flask import Blueprint

testing_bp = Blueprint('testing', __name__)

@testing_bp.route("/")
def home():
    return {"message": "API is running"}



