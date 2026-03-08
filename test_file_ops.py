import unittest
import tempfile
import os
from file_ops import copiar_archivo, eliminar_archivo

class TestFileOps(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.src = os.path.join(self.temp_dir.name, "Black.txt")
        self.dst = os.path.join(self.temp_dir.name, "copia_Black.txt")

        with open(self.src, "w") as f:
            f.write("Hola mundo")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_copiar_archivo(self):
        resultado = copiar_archivo(self.src, self.dst)
        self.assertTrue(resultado)
        self.assertTrue(os.path.exists(self.dst))

    def test_eliminar_archivo(self):
        copiar_archivo(self.src, self.dst)
        resultado = eliminar_archivo(self.dst)
        self.assertTrue(resultado)
        self.assertFalse(os.path.exists(self.dst))

if __name__ == "__main__":
    unittest.main()

