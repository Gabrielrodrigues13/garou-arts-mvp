import unittest
from app import create_app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.app = create_app({'TESTING': True})
        self.client = self.app.test_client()

    def test_index(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Garou Arts', response.data)

    def test_rota_inexistente(self):
        self.assertEqual(self.client.get('/inexistente').status_code, 404)

    def test_configuracao_isolada(self):
        self.assertFalse(create_app().testing)
        self.assertTrue(self.app.testing)


if __name__ == '__main__':
    unittest.main()
