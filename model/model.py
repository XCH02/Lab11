import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()

        connessioni =  DAO.read_edges(year)
        #dizionario
        if connessioni is None:
            print("Non sono presenti stazioni connessi")
        else:
            for connessione in connessioni:
                id1=connessione["id_stazione1"]
                id2=connessione["id_stazione2"]
                self.G.add_edge(id1, id2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO

        lista_stazioni = []
        nodi=list(self.G.nodes())
        stazioni=DAO.read_all_stazioni()
        for stazione in stazioni:
            for nodo in nodi:
                if stazione not in lista_stazioni:
                    if stazione.id == nodo:
                        lista_stazioni.append(stazione)
        return lista_stazioni


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        #lista di nodi collegati a nodi.id
        vicini=list(self.G.neighbors(node.id))
        return len(vicini)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        num_connessioni = list(nx.connected_components(self.G))
        return len(num_connessioni)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)

        return a


    def get_reachable_bfs_tree(self, start):
        #networkx visita tutti innodi raggiungibili partendo da quella stazione scelta
        tree=nx.bfs_tree(self.G,source = start.id)

        result = list(tree.nodes) #lista nodi
        result.remove(start.id)
        stazioni = self.get_nodes()

        lista= []
        for stazione in stazioni:
            for nodo in result:
                if stazione.id == nodo:
                    lista.append(stazione)

        return lista


    def get_reachable_iterative(self, start):
        #visita nodo iniziale
        visitati= [start.id]
        da_visitare= [start.id]

        while len(da_visitare)>0:
            #prende un nodo dalla lista
            corrente =da_visitare.pop(0)
            #qui cerca tutti i suoi vicini
            for vicino in self.G.neighbors(corrente):
                #se il vicino non è ancora stato visitato lo aggiungo ad entrambi
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)
        #rimuovo il nodo iniziale
        visitati.remove(start.id)

        stazioni = DAO.read_all_stazioni()

        lista = []

        for stazione in stazioni:
            for nodo in visitati:
                if stazione.id == nodo:
                    lista.append(stazione)


        return lista
