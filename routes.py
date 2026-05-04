from flask import request, jsonify
from models import db, Admin, Opportunity
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, login_required, current_user, logout_user
import secrets
from datetime import datetime, timedelta

reset_tokens = {}

def init_routes(app):

    # ---------------- SIGNUP ----------------
    @app.route('/signup', methods=['POST'])
    def signup():
        data = request.get_json()

        if Admin.query.filter_by(email=data['email']).first():
            return jsonify({"error": "Email already exists"}), 400

        user = Admin(
            full_name=data['full_name'],
            email=data['email'],
            password_hash=generate_password_hash(data['password'])
        )

        db.session.add(user)
        db.session.commit()

        return jsonify({"message": "Signup success"}), 201


    # ---------------- LOGIN ----------------
    @app.route('/login', methods=['POST'])
    def login():
        data = request.get_json()

        user = Admin.query.filter_by(email=data['email']).first()

        if not user or not check_password_hash(user.password_hash, data['password']):
            return jsonify({"error": "Invalid email or password"}), 401

        login_user(user)
        return jsonify({"message": "Login success"})


    # ---------------- LOGOUT ----------------
    @app.route('/logout', methods=['POST'])
    @login_required
    def logout():
        logout_user()
        return jsonify({"message": "Logged out"})


    # ---------------- FORGOT PASSWORD ----------------
    @app.route('/forgot-password', methods=['POST'])
    def forgot_password():
        data = request.get_json()
        email = data.get('email')

        user = Admin.query.filter_by(email=email).first()

        if user:
            token = secrets.token_urlsafe(16)

            reset_tokens[token] = {
                "user_id": user.id,
                "expiry": datetime.utcnow() + timedelta(hours=1)
            }

            print(f"RESET LINK: http://127.0.0.1:5000/reset-password/{token}")

        return jsonify({"message": "If email exists, reset link sent"})


    # ---------------- RESET PASSWORD ----------------
    @app.route('/reset-password/<token>', methods=['POST'])
    def reset_password(token):
        data = request.get_json()
        new_password = data.get('password')

        token_data = reset_tokens.get(token)

        if not token_data:
            return jsonify({"error": "Invalid or expired token"}), 400

        if datetime.utcnow() > token_data["expiry"]:
            return jsonify({"error": "Token expired"}), 400

        user = Admin.query.get(token_data["user_id"])
        user.password_hash = generate_password_hash(new_password)

        db.session.commit()
        del reset_tokens[token]

        return jsonify({"message": "Password reset successful"})


    # ---------------- GET ALL OPPORTUNITIES ----------------
    @app.route('/opportunities', methods=['GET'])
    @login_required
    def get_all():
        ops = Opportunity.query.filter_by(admin_id=current_user.id).all()

        return jsonify([
            {
                "id": o.id,
                "name": o.name,
                "category": o.category,
                "duration": o.duration,
                "start_date": o.start_date,
                "description": o.description
            } for o in ops
        ])


    # ---------------- CREATE OPPORTUNITY ----------------
    @app.route('/opportunities', methods=['POST'])
    @login_required
    def create():
        data = request.get_json()

        op = Opportunity(
            name=data['name'],
            duration=data['duration'],
            start_date=data['start_date'],
            description=data['description'],
            skills=data['skills'],
            category=data['category'],
            future_opportunities=data['future_opportunities'],
            max_applicants=data.get('max_applicants'),
            admin_id=current_user.id
        )

        db.session.add(op)
        db.session.commit()

        return jsonify({"message": "Opportunity created"}), 201


    # ---------------- GET ONE ----------------
    @app.route('/opportunities/<int:id>', methods=['GET'])
    @login_required
    def get_one(id):
        op = Opportunity.query.get(id)

        if not op or op.admin_id != current_user.id:
            return jsonify({"error": "Not found"}), 404

        return jsonify({
            "id": op.id,
            "name": op.name,
            "duration": op.duration,
            "start_date": op.start_date,
            "description": op.description,
            "skills": op.skills,
            "category": op.category,
            "future_opportunities": op.future_opportunities,
            "max_applicants": op.max_applicants
        })


    # ---------------- UPDATE ----------------
    @app.route('/opportunities/<int:id>', methods=['PUT'])
    @login_required
    def update(id):
        op = Opportunity.query.get(id)

        if not op or op.admin_id != current_user.id:
            return jsonify({"error": "Not found"}), 404

        data = request.get_json()

        for key in data:
            setattr(op, key, data[key])

        db.session.commit()

        return jsonify({"message": "Updated"})


    # ---------------- DELETE ----------------
    @app.route('/opportunities/<int:id>', methods=['DELETE'])
    @login_required
    def delete(id):
        op = Opportunity.query.get(id)

        if not op or op.admin_id != current_user.id:
            return jsonify({"error": "Not found"}), 404

        db.session.delete(op)
        db.session.commit()

        return jsonify({"message": "Deleted"})