import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._artists = []
        self._idMapArtists = None

    def getAllCountries(self):
        return DAO.getAllCountries()

    def creaGrafo(self, state, righemin):

        self._graph.clear()
        self._artists = DAO.getAllNodes(state,righemin)
        self._idMapArtists = {a.ArtistId: a for a in self._artists}
        self._graph.add_nodes_from(self._artists)

        coppie = DAO.getAllEdges(state)

        self.addEdges(coppie,state)


    def addEdges(self, coppie,state):
        for c in coppie:
            idA = c["idA"]
            idB = c["idB"]
            ArtistaA = self._idMapArtists.get(idA)
            ArtistaB = self._idMapArtists.get(idB)
            if ArtistaA is None or ArtistaB is None:
                continue

            peso = DAO.getPeso(idA,idB,state)

            self._graph.add_edge(ArtistaA, ArtistaB, weight=peso)



    def getGraphDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)


