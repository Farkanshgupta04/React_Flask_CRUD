import React, { useState, useEffect } from 'react';
import { getComments, createComment, updateComment, deleteComment } from '../services/api';
import '../styles/CommentSection.css';

const CommentSection = ({ taskId }) => {
  const [comments, setComments] = useState([]);
  const [newComment, setNewComment] = useState('');
  const [editingId, setEditingId] = useState(null);
  const [editContent, setEditContent] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchComments();
  }, [taskId]);

  const fetchComments = async () => {
    try {
      setLoading(true);
      const data = await getComments(taskId);
      setComments(data);
    } catch (error) {
      console.error('Error fetching comments:', error);
      alert('Failed to load comments');
    } finally {
      setLoading(false);
    }
  };

  const handleAddComment = async (e) => {
    e.preventDefault();
    if (!newComment.trim()) return;

    try {
      const commentData = {
        content: newComment,
        task_id: taskId
      };
      await createComment(commentData);
      setNewComment('');
      fetchComments();
    } catch (error) {
      console.error('Error creating comment:', error);
      alert('Failed to create comment');
    }
  };

  const handleUpdateComment = async (id) => {
    if (!editContent.trim()) return;

    try {
      await updateComment(id, { content: editContent });
      setEditingId(null);
      setEditContent('');
      fetchComments();
    } catch (error) {
      console.error('Error updating comment:', error);
      alert('Failed to update comment');
    }
  };

  const handleDeleteComment = async (id) => {
    if (!window.confirm('Are you sure you want to delete this comment?')) return;

    try {
      await deleteComment(id);
      fetchComments();
    } catch (error) {
      console.error('Error deleting comment:', error);
      alert('Failed to delete comment');
    }
  };

  const startEditing = (comment) => {
    setEditingId(comment.id);
    setEditContent(comment.content);
  };

  const cancelEditing = () => {
    setEditingId(null);
    setEditContent('');
  };

  return (
    <div className="comment-section">
      <h3>Comments ({comments.length})</h3>

      <form className="comment-form" onSubmit={handleAddComment}>
        <textarea
          value={newComment}
          onChange={(e) => setNewComment(e.target.value)}
          placeholder="Add a comment..."
          rows="3"
        />
        <button type="submit" className="btn btn-primary btn-sm">
          Add Comment
        </button>
      </form>

      {loading ? (
        <p className="loading">Loading comments...</p>
      ) : (
        <div className="comments-list">
          {comments.length === 0 ? (
            <p className="no-comments">No comments yet. Be the first to comment!</p>
          ) : (
            comments.map(comment => (
              <div key={comment.id} className="comment-item">
                {editingId === comment.id ? (
                  <div className="comment-edit">
                    <textarea
                      value={editContent}
                      onChange={(e) => setEditContent(e.target.value)}
                      rows="3"
                    />
                    <div className="comment-actions">
                      <button
                        className="btn btn-primary btn-sm"
                        onClick={() => handleUpdateComment(comment.id)}
                      >
                        Save
                      </button>
                      <button
                        className="btn btn-secondary btn-sm"
                        onClick={cancelEditing}
                      >
                        Cancel
                      </button>
                    </div>
                  </div>
                ) : (
                  <>
                    <p className="comment-content">{comment.content}</p>
                    <div className="comment-meta">
                      <span className="comment-date">
                        {new Date(comment.created_at).toLocaleString()}
                      </span>
                      <div className="comment-actions">
                        <button
                          className="btn-link"
                          onClick={() => startEditing(comment)}
                        >
                          Edit
                        </button>
                        <button
                          className="btn-link btn-danger"
                          onClick={() => handleDeleteComment(comment.id)}
                        >
                          Delete
                        </button>
                      </div>
                    </div>
                  </>
                )}
              </div>
            ))
          )}
        </div>
      )}
    </div>
  );
};

export default CommentSection;
