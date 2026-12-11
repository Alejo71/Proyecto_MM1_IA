import unittest

from modelo_mm1 import ejecutar, teoria_mm1


class ModeloMM1Test(unittest.TestCase):
    def test_teoria_estable(self):
        resultado = teoria_mm1(0.8, 1.0)
        self.assertAlmostEqual(resultado["rho"], 0.8)
        self.assertAlmostEqual(resultado["L"], 4.0)

    def test_teoria_inestable(self):
        self.assertIsNone(teoria_mm1(1.05, 1.0))

    def test_simulacion_reproducible(self):
        parametros = {
            "lam": 0.8,
            "mu": 1.0,
            "vehiculos": 1000,
            "warmup": 100,
            "replicas": 5,
            "semilla": 42,
        }
        primero = ejecutar(parametros)
        segundo = ejecutar(parametros)
        self.assertEqual(primero, segundo)

    def test_ley_little_cercana(self):
        parametros = {
            "lam": 0.8,
            "mu": 1.0,
            "vehiculos": 10000,
            "warmup": 1000,
            "replicas": 10,
            "semilla": 42,
        }
        resultado = ejecutar(parametros)
        diferencia = resultado["ley_little"]["diferencia_absoluta"]
        self.assertLess(diferencia, 0.2)


if __name__ == "__main__":
    unittest.main()
