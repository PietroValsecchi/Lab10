from networkx import Graph

from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._filiali = DAO.get_filiale(self)
        self._bonifici = DAO.get_bonifico(self)
        self._banche = DAO.get_banca(self)

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        for f in self._filiali.values():
            if f.id is not None:
                self.G.add_node(f.id)
        edges = self.get_all_edges()
        for origine, destinazione, dati in edges:
            if dati["weight"] >= threshold:
                self.G.add_edge(origine, destinazione, weight=dati["weight"])

        return self.G


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()




    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """

        return self.G.number_of_nodes()


    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """

        g = Graph()
        valore= {}
        for b in self._bonifici.values():
            origine = b.id_filiale_origine
            destinazione = b.id_filiale_destinazione
            if origine is not None:
                if destinazione is not None:
                    transazione = tuple(sorted((origine, destinazione)))
                    if transazione not in valore:
                        valore[transazione] = []
                    valore[transazione].append(b.importo)
        for transazione, importo in valore.items():
            media = sum(importo) / len(importo)
            g.add_edge(transazione[0], transazione[1], weight=media)
        return g.edges(data=True)







