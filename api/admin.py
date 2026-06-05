from flask import Blueprint, request, jsonify
from models.user import User
from app import db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/users', methods=['GET'])
def list_users():
    # Implement token-based role check here
    users = User.query.all()
    user_list = [{"id": u.id, "username": u.username, "role": u.role} for u in users]
    return jsonify(user_list)

@admin_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user_role(user_id):
    # Implement token-based role check here
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    new_role = data.get('role')
    if new_role not in ['user', 'admin']:
        return jsonify({"error": "Invalid role"}), 400
        
    user.role = new_role
    db.session.commit()
    return jsonify({"message": "User role updated successfully"})