# Task Manager Application

A full-stack task management application built with Flask (Python) and React, featuring task and comment CRUD operations with automated testing.

## 🎯 Project Overview

This project demonstrates:
- **Task #1**: Complete backend API for comment CRUD operations with automated tests
- **Task #2**: Full-featured frontend interface for task and comment management

## 🏗️ Architecture & Design Decisions

### Backend (Flask)
- **Modular Structure**: Organized into models, routes, and tests for maintainability
- **Blueprint Pattern**: Used Flask blueprints for clean API organization
- **SQLAlchemy ORM**: For database abstraction and easier migrations
- **RESTful API Design**: Following REST principles for consistent endpoints
- **Cascade Delete**: Comments are automatically deleted when parent task is removed

### Frontend (React)
- **Component-Based**: Reusable components (TaskCard, TaskForm, CommentSection)
- **Service Layer**: Centralized API calls in `services/api.js`
- **State Management**: Using React hooks (useState, useEffect)
- **Responsive Design**: Mobile-friendly UI with CSS Grid and Flexbox
- **Real-time Updates**: Automatic refetching after CRUD operations

### Database Schema
```
Task
├── id (Primary Key)
├── title (Required)
├── description
├── status (pending/in-progress/completed)
├── created_at
├── updated_at
└── comments (One-to-Many relationship)

Comment
├── id (Primary Key)
├── content (Required)
├── task_id (Foreign Key → Task)
├── created_at
└── updated_at
```

## 📋 Assumptions Made

1. **Authentication**: Not implemented for this assessment (would be added in production)
2. **Database**: Using SQLite for simplicity (easily switchable to PostgreSQL/MySQL)
3. **Comment Ownership**: Comments don't have user attribution (simplified for assessment)
4. **Validation**: Basic validation on required fields (can be extended)
5. **Pagination**: Not implemented (suitable for smaller datasets)
6. **Error Handling**: Basic error handling with user-friendly messages
7. **CORS**: Enabled for all origins (would be restricted in production)

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

   The backend will start on `http://localhost:5000`

6. **Run tests**:
   ```bash
   python -m pytest tests/ -v
   # OR
   python tests/test_comments.py
   python tests/test_tasks.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm start
   ```

   The frontend will start on `http://localhost:3000`

## 🔌 API Endpoints

### Tasks
- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/<id>` - Get single task
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

### Comments (Task #1)
- `GET /api/comments` - Get all comments
- `GET /api/comments/task/<task_id>` - Get comments for a task
- `GET /api/comments/<id>` - Get single comment
- `POST /api/comments` - Create new comment
- `PUT /api/comments/<id>` - Update comment
- `DELETE /api/comments/<id>` - Delete comment

## ✅ Testing

The project includes comprehensive automated tests for all CRUD operations:

### Comment API Tests
- ✅ Create comment with valid data
- ✅ Create comment with missing required fields
- ✅ Create comment with invalid task ID
- ✅ Get all comments
- ✅ Get comments by task ID
- ✅ Get single comment
- ✅ Update comment
- ✅ Delete comment
- ✅ Cascade delete (comments deleted with task)

### Running Tests
```bash
cd backend
python -m pytest tests/ -v
```

## 🎨 Features

### Task Management
- ✅ Create, read, update, delete tasks
- ✅ Status management (Pending, In Progress, Completed)
- ✅ Filter tasks by status
- ✅ Task counter for each status
- ✅ Responsive card layout

### Comment System
- ✅ Add comments to tasks
- ✅ Edit existing comments
- ✅ Delete comments
- ✅ Real-time comment counter
- ✅ Timestamp display
- ✅ Inline editing

## 🔧 Technical Debt & Trade-offs

1. **SQLite Database**: Used for quick setup; would migrate to PostgreSQL for production
2. **No Authentication**: Skipped to focus on core CRUD functionality
3. **Basic Validation**: Could be enhanced with more comprehensive validation rules
4. **No Pagination**: Works fine for small datasets; would add for production
5. **Limited Error Messages**: Could provide more detailed error feedback
6. **No Loading States**: Could add skeleton screens for better UX
7. **No Optimistic Updates**: Currently refetches data after each operation

## 📁 Project Structure

```
.
├── backend/
│   ├── app.py                 # Flask application factory
│   ├── models/
│   │   ├── task.py           # Task model
│   │   └── comment.py        # Comment model
│   ├── routes/
│   │   ├── task_routes.py    # Task API endpoints
│   │   └── comment_routes.py # Comment API endpoints
│   ├── tests/
│   │   ├── test_tasks.py     # Task API tests
│   │   └── test_comments.py  # Comment API tests
│   └── requirements.txt       # Python dependencies
│
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/
    │   │   ├── TaskCard.js       # Task display component
    │   │   ├── TaskForm.js       # Task create/edit form
    │   │   └── CommentSection.js # Comment management
    │   ├── services/
    │   │   └── api.js           # API service layer
    │   ├── styles/              # CSS files
    │   ├── App.js              # Main application
    │   └── index.js            # Entry point
    └── package.json            # npm dependencies
```

## 🌟 Highlights

1. **Clean Architecture**: Separation of concerns with clear folder structure
2. **Comprehensive Testing**: All comment CRUD operations are tested
3. **RESTful API**: Following best practices for API design
4. **Responsive UI**: Works on desktop and mobile devices
5. **Error Handling**: Graceful error handling with user feedback
6. **Code Quality**: Consistent naming conventions and code style

## 🔮 Future Enhancements

- User authentication and authorization
- Real-time updates with WebSockets
- File attachments for tasks/comments
- Task assignment to users
- Due dates and reminders
- Search and advanced filtering
- Dark mode support
- Export tasks to CSV/PDF

## 📝 Notes

- The application uses an in-memory SQLite database by default
- All timestamps are in UTC
- The frontend proxies API requests to avoid CORS issues in development
- Tests use an in-memory database for isolation

## 👨‍💻 Development

This project was built with maintainability and scalability in mind, following software engineering best practices:
- Clean code principles
- SOLID principles
- DRY (Don't Repeat Yourself)
- Proper error handling
- Comprehensive testing

---

Built as part of the Beer Software Associate Software Engineer assessment.
