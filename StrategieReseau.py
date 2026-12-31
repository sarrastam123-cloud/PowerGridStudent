from collections import deque
from Terrain import Terrain, Case
from collections import deque

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []


class StrategieReseauAuto(StrategieReseau):

    def trouver_chemin(self, t: Terrain, depart: tuple[int, int], arrivee: tuple[int, int]):
        file = deque([depart])
        parents = {depart: None}

        while file:
            position = file.popleft()

            if position == arrivee:
                chemin = []
                while position is not None:
                    chemin.append(position)
                    position = parents[position]
                return chemin[::-1]

            ligne, colonne = position

            voisins = [
                (ligne - 1, colonne),
                (ligne + 1, colonne),
                (ligne, colonne - 1),
                (ligne, colonne + 1)
            ]

            for voisin in voisins:
                i, j = voisin

                if not (0 <= i < t.hauteur and 0 <= j < t.largeur):
                    continue

                if t.cases[i][j] == Case.OBSTACLE:
                    continue

                if voisin not in parents:
                    parents[voisin] = position
                    file.append(voisin)

        return []

    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        entree = t.get_entree()

        hauteur = t.hauteur if t.hauteur else len(t.cases)
        largeur = t.largeur if t.largeur else (len(t.cases[0]) if hauteur else 0)
        if entree is None or hauteur == 0 or largeur == 0:
            return -1, {}, []

        clients = set(t.get_clients())
        cibles = set(clients)
        noeuds = {0: entree}
        coord_to_id = {entree: 0}
        arcs = []
        next_id = 1

        def bfs(depart, a_atteindre):
            parent = {depart: None}
            file = deque([depart])
            atteint = None
            while file:
                r, c = file.popleft()
                if (r, c) in a_atteindre:
                    atteint = (r, c)
                    break
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < hauteur and 0 <= nc < largeur and (nr, nc) not in parent:
                        parent[(nr, nc)] = (r, c)
                        file.append((nr, nc))
            if atteint is None:
                return []
            chemin = []
            cur = atteint
            while cur is not None:
                chemin.append(cur)
                cur = parent[cur]
            chemin.reverse()
            return chemin

        while cibles:
            chemin = bfs(entree, cibles)
            if not chemin:
                break
            for i in range(len(chemin) - 1):
                u, v = chemin[i], chemin[i + 1]
                if u not in coord_to_id:
                    coord_to_id[u] = next_id
                    noeuds[next_id] = u
                    next_id += 1
                if v not in coord_to_id:
                    coord_to_id[v] = next_id
                    noeuds[next_id] = v
                    next_id += 1
                a, b = sorted((coord_to_id[u], coord_to_id[v]))
                if (a, b) not in arcs:
                    arcs.append((a, b))
            for coord in chemin:
                cibles.discard(coord)


        return 0, noeuds, arcs