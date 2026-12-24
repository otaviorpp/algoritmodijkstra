import unittest

from dijkstra import CIDADES, Grafo, montar_grafo


class Dijkstra(unittest.TestCase):
    def test_caminho_com_parada_pode_ser_mais_curto(self):
        g = Grafo()
        g.adicionar_aresta("a", "b", 10)
        g.adicionar_aresta("a", "c", 2)
        g.adicionar_aresta("c", "b", 3)
        self.assertEqual(g.dijkstra("a"), {"a": 0, "b": 5, "c": 2})

    def test_cidade_sem_caminho_fica_infinita(self):
        g = Grafo()
        g.adicionar_aresta("a", "b", 1)
        g.adicionar_vertice("ilha")
        self.assertEqual(g.dijkstra("a")["ilha"], float("inf"))

    def test_todas_as_cidades_do_exercicio_tem_caminho(self):
        d = montar_grafo().dijkstra("Criciúma")
        self.assertEqual(set(d), set(CIDADES))
        self.assertLess(max(d.values()), float("inf"))


if __name__ == "__main__":
    unittest.main()
