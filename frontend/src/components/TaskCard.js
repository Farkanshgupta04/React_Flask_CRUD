import React from 'react';
import CommentSection from './CommentSection';
import '../styles/TaskCard.css';

const TaskCard = ({ task, onEdit, onDelete, onStatusChange }) => {
  const getStatusClass = (status) => {
    switch (status) {
      case 'completed':
        return 'status-completed';
      case 'in-progress':
        return 'status-in-progress';
      default:
        return 'status-pending';
    }
  };

  const handleStatusChange = (e) => {
    e.stopPropagation();
    onStatusChange(task.id, e.target.value);
  };

  return (
    <div className="task-card">
      <div className="task-header">
        <div className="task-title-section">
          <h3>{task.title}</h3>
          <select
            className={`status-badge ${getStatusClass(task.status)}`}
            value={task.status}
            onChange={handleStatusChange}
            onClick={(e) => e.stopPropagation()}
          >
            <option value="pending">Pending</option>
            <option value="in-progress">In Progress</option>
            <option value="completed">Completed</option>
          </select>
        </div>
        <div className="task-actions">
          <button className="btn btn-icon" onClick={() => onEdit(task)} title="Edit">
            ✏️
          </button>
          <button className="btn btn-icon" onClick={() => onDelete(task.id)} title="Delete">
            🗑️
          </button>
        </div>
      </div>

      {task.description && (
        <p className="task-description">{task.description}</p>
      )}

      <div className="task-meta">
        <small>Created: {new Date(task.created_at).toLocaleDateString()}</small>
      </div>

      <CommentSection taskId={task.id} />
    </div>
  );
};

export default TaskCard;
