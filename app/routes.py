from flask import Blueprint, request, jsonify
from app import db
from app.models import Comment

comment_bp = Blueprint("comments", __name__)

# ➕ Add Comment
@comment_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    data = request.get_json()
    comment = Comment(task_id=task_id, content=data["content"])
    db.session.add(comment)
    db.session.commit()
    return jsonify(comment.to_dict()), 201

# 📄 Get Comments
@comment_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return jsonify([c.to_dict() for c in comments])

# ✏️ Edit Comment
@comment_bp.route("/comments/<int:comment_id>", methods=["PUT"])
def update_comment(comment_id):
    data = request.get_json()
    comment = Comment.query.get_or_404(comment_id)
    comment.content = data["content"]
    db.session.commit()
    return jsonify(comment.to_dict())

# ❌ Delete Comment
@comment_bp.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"})
