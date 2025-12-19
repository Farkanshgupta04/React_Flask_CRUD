import unittest
import json
from app import create_app, db
from models.task import Task
from models.comment import Comment

class CommentAPITestCase(unittest.TestCase):
    """Test case for Comment CRUD APIs"""
    
    def setUp(self):
        """Set up test client and database"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            # Create a test task
            task = Task(title='Test Task', description='Test Description')
            db.session.add(task)
            db.session.commit()
            self.test_task_id = task.id
    
    def tearDown(self):
        """Clean up after each test"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_create_comment(self):
        """Test creating a new comment"""
        response = self.client.post('/api/comments', 
            json={
                'content': 'This is a test comment',
                'task_id': self.test_task_id
            })
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['content'], 'This is a test comment')
        self.assertEqual(data['task_id'], self.test_task_id)
        self.assertIn('id', data)
        self.assertIn('created_at', data)
    
    def test_create_comment_missing_content(self):
        """Test creating comment without content"""
        response = self.client.post('/api/comments', 
            json={'task_id': self.test_task_id})
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_create_comment_missing_task_id(self):
        """Test creating comment without task_id"""
        response = self.client.post('/api/comments', 
            json={'content': 'Test comment'})
        
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_create_comment_invalid_task(self):
        """Test creating comment with non-existent task"""
        response = self.client.post('/api/comments', 
            json={
                'content': 'Test comment',
                'task_id': 9999
            })
        
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)
    
    def test_get_all_comments(self):
        """Test retrieving all comments"""
        # Create multiple comments
        with self.app.app_context():
            comment1 = Comment(content='Comment 1', task_id=self.test_task_id)
            comment2 = Comment(content='Comment 2', task_id=self.test_task_id)
            db.session.add_all([comment1, comment2])
            db.session.commit()
        
        response = self.client.get('/api/comments')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
    
    def test_get_comments_by_task(self):
        """Test retrieving comments for a specific task"""
        # Create comments for test task
        with self.app.app_context():
            comment1 = Comment(content='Comment 1', task_id=self.test_task_id)
            comment2 = Comment(content='Comment 2', task_id=self.test_task_id)
            db.session.add_all([comment1, comment2])
            db.session.commit()
        
        response = self.client.get(f'/api/comments/task/{self.test_task_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
        self.assertTrue(all(c['task_id'] == self.test_task_id for c in data))
    
    def test_get_comments_by_invalid_task(self):
        """Test retrieving comments for non-existent task"""
        response = self.client.get('/api/comments/task/9999')
        self.assertEqual(response.status_code, 404)
    
    def test_get_single_comment(self):
        """Test retrieving a single comment by ID"""
        # Create a comment
        with self.app.app_context():
            comment = Comment(content='Test comment', task_id=self.test_task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        
        response = self.client.get(f'/api/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['id'], comment_id)
        self.assertEqual(data['content'], 'Test comment')
    
    def test_get_nonexistent_comment(self):
        """Test retrieving a non-existent comment"""
        response = self.client.get('/api/comments/9999')
        self.assertEqual(response.status_code, 404)
    
    def test_update_comment(self):
        """Test updating an existing comment"""
        # Create a comment
        with self.app.app_context():
            comment = Comment(content='Original content', task_id=self.test_task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        
        response = self.client.put(f'/api/comments/{comment_id}',
            json={'content': 'Updated content'})
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['content'], 'Updated content')
        self.assertEqual(data['id'], comment_id)
    
    def test_update_comment_no_data(self):
        """Test updating comment without data"""
        with self.app.app_context():
            comment = Comment(content='Test content', task_id=self.test_task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        
        response = self.client.put(f'/api/comments/{comment_id}', json={})
        self.assertEqual(response.status_code, 400)
    
    def test_update_nonexistent_comment(self):
        """Test updating a non-existent comment"""
        response = self.client.put('/api/comments/9999',
            json={'content': 'Updated content'})
        self.assertEqual(response.status_code, 404)
    
    def test_delete_comment(self):
        """Test deleting a comment"""
        # Create a comment
        with self.app.app_context():
            comment = Comment(content='Test content', task_id=self.test_task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        
        response = self.client.delete(f'/api/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('message', data)
        
        # Verify comment is deleted
        response = self.client.get(f'/api/comments/{comment_id}')
        self.assertEqual(response.status_code, 404)
    
    def test_delete_nonexistent_comment(self):
        """Test deleting a non-existent comment"""
        response = self.client.delete('/api/comments/9999')
        self.assertEqual(response.status_code, 404)
    
    def test_comment_cascade_delete_with_task(self):
        """Test that comments are deleted when task is deleted"""
        # Create comment
        with self.app.app_context():
            comment = Comment(content='Test content', task_id=self.test_task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        
        # Delete the task
        response = self.client.delete(f'/api/tasks/{self.test_task_id}')
        self.assertEqual(response.status_code, 200)
        
        # Verify comment is also deleted
        response = self.client.get(f'/api/comments/{comment_id}')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
