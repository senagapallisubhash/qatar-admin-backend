from flask import Flask, jsonify
from config import Config
from models import db, Admin
from flask_login import LoginManager
from routes import init_routes

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.unauthorized_handler
def unauthorized():
    return jsonify({"error": "Unauthorized"}), 401

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

init_routes(app)

@app.route('/')
def home():
    return "Backend Running"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)