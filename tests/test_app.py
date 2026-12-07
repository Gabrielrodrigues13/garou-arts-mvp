import unittest
from app import app


class AppTest(unittest.TestCase):
    def test_index(self):
        with app.test_client() as client:
            response = client.get('/')
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Garou Arts', response.data)


if __name__ == '__main__':
    unittest.main()
