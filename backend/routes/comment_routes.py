from flask import Blueprint, request, jsonify
from extensions import db
from models.comment import Comment
from models.task import Task

comment_bp = Blueprint('comments', __name__)

@comment_bp.route('', methods=['GET'])
def get_all_comments():
    """Get all comments"""
    comments = Comment.query.order_by(Comment.created_at.desc()).all()
    return jsonify([comment.to_dict() for comment in comments]), 200

@comment_bp.route('/task/<int:task_id>', methods=['GET'])
def get_comments_by_task(task_id):
    """Get all comments for a specific task"""
    # Verify task exists
    task = Task.query.get_or_404(task_id)
    comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.desc()).all()
    return jsonify([comment.to_dict() for comment in comments]), 200

@comment_bp.route('/<int:comment_id>', methods=['GET'])
def get_comment(comment_id):
    """Get a single comment by ID"""
    comment = Comment.query.get_or_404(comment_id)
    return jsonify(comment.to_dict()), 200

@comment_bp.route('', methods=['POST'])
def create_comment():
    """Create a new comment for a task"""
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    if 'content' not in data:
        return jsonify({'error': 'Content is required'}), 400
    
    if 'task_id' not in data:
        return jsonify({'error': 'Task ID is required'}), 400
    
    # Verify task exists
    task = Task.query.get(data['task_id'])
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    comment = Comment(
        content=data['content'],
        task_id=data['task_id']
    )
    
    db.session.add(comment)
    db.session.commit()
    
    return jsonify(comment.to_dict()), 201

@comment_bp.route('/<int:comment_id>', methods=['PUT'])
def update_comment(comment_id):
    """Update an existing comment"""
    comment = Comment.query.get_or_404(comment_id)
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    if 'content' in data:
        comment.content = data['content']
    
    # Allow updating task_id if provided
    if 'task_id' in data:
        task = Task.query.get(data['task_id'])
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        comment.task_id = data['task_id']
    
    db.session.commit()
    
    return jsonify(comment.to_dict()), 200

@comment_bp.route('/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    """Delete a comment"""
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    
    return jsonify({'message': 'Comment deleted successfully'}), 200
