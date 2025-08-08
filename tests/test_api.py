import unittest
from main import app
from database import DatabaseManager
import json

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.db = DatabaseManager()
        self.db.connect()
        self.db.execute_query("DELETE FROM items")  # Clean table before tests

    def test_create_and_get_item(self):
        # Test item creation
        test_item = {"name": "Test Item", "description": "Test Description"}
        response = self.app.post(
            '/api/items',
            data=json.dumps(test_item),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        item_id = json.loads(response.data)['id']

        # Test getting created item
        response = self.app.get(f'/api/items/{item_id}')
        self.assertEqual(response.status_code, 200)
        item_data = json.loads(response.data)
        self.assertEqual(item_data['name'], test_item['name'])
        self.assertEqual(item_data['description'], test_item['description'])

    def test_get_nonexistent_item(self):
        response = self.app.get('/api/items/999')
        self.assertEqual(response.status_code, 404)

    def tearDown(self):
        self.db.execute_query("DELETE FROM items")
        self.db.disconnect()

if __name__ == '__main__':
    unittest.main()