import unittest
from main import agregar_dispositivo, listar_dispositivos, actualizar_dispositivo, eliminar_dispositivo

class TestAPI(unittest.TestCase):

    def test_post(self):
        response = agregar_dispositivo("Switch1", "switch1@example.com")
        self.assertEqual(response.status_code, 201)

    def test_get(self):
        response = listar_dispositivos()
        self.assertEqual(response.status_code, 200)

    def test_put(self):
        response = actualizar_dispositivo(1, "Switch1 Updated", "switch1_updated@example.com")
        self.assertIn(response.status_code, [200, 204])

    def test_delete(self):
        response = eliminar_dispositivo(1)
        self.assertIn(response.status_code, [200, 204])

if __name__ == '__main__':
    unittest.main()
