from flask import Blueprint, jsonify

user_bp = Blueprint("user", __name__)

@user_bp.route("/user_info", methods=["GET"])
def user_info():
    # 這裡可以放置獲取用戶信息的邏輯
    return jsonify({"username": "test_user", "email": "test@example.com"})
