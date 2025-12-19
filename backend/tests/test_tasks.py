import unittest
import json
from app import create_app, db
from models.task import Task

class TaskAPITestCase(unittest.TestCase):
    """Test case for Task CRUD APIs"""
    
    def setUp(self):
        """Set up test client and database"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
    
    def tearDown(self):
        """Clean up after each test"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def test_create_task(self):
        """Test creating a new task"""
        response = self.client.post('/api/tasks', 
            json={
                'title': 'Test Task',
                'description': 'Test Description',
                'status': 'pending'
            })
        
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test Task')
        self.assertEqual(data['description'], 'Test Description')
        self.assertEqual(data['status'], 'pending')
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks"""
        with self.app.app_context():
            task1 = Task(title='Task 1')
            task2 = Task(title='Task 2')
            db.session.add_all([task1, task2])
            db.session.commit()
        
        response = self.client.get('/api/tasks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
    
    def test_get_single_task(self):
        """Test retrieving a single task"""
        with self.app.app_context():
            task = Task(title='Test Task')
            db.session.add(task)
            db.session.commit()
            task_id = task.id
        
        response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test Task')
    
    def test_update_task(self):
        """Test updating a task"""
        with self.app.app_context():
            task = Task(title='Original Title')
            db.session.add(task)
            db.session.commit()
            task_id = task.id
        
        response = self.client.put(f'/api/tasks/{task_id}',
            json={'title': 'Updated Title', 'status': 'completed'})
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Updated Title')
        self.assertEqual(data['status'], 'completed')
    
    def test_delete_task(self):
        """Test deleting a task"""
        with self.app.app_context():
            task = Task(title='Test Task')
            db.session.add(task)
            db.session.commit()
            task_id = task.id
        
        response = self.client.delete(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 200)
        
        response = self.client.get(f'/api/tasks/{task_id}')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()
