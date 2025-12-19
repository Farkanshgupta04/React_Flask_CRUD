import unittest
from tests.test_tasks import TaskAPITestCase
from tests.test_comments import CommentAPITestCase

def suite():
    """Create test suite"""
    test_suite = unittest.TestSuite()
    test_suite.addTest(unittest.makeSuite(TaskAPITestCase))
    test_suite.addTest(unittest.makeSuite(CommentAPITestCase))
    return test_suite

if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())
