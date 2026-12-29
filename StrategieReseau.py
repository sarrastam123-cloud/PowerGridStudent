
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
        clients = t.get_clients()

        if entree == (-1, -1):
            return -1, {}, []
    
        positions = [entree]
        noeuds = {0: entree}
        arcs = []

        for client in clients:
            chemin = self.trouver_chemin(t, entree, client)

            if not chemin:
                return -1, {}, []
            for position in chemin:
                if position not in positions:
                    nouvel_id = len(positions)
                    positions.append(position)
                    noeuds[nouvel_id] = position

            for i in range(len(chemin) - 1):
                id1 = positions.index(chemin[i])
                id2 = positions.index(chemin[i + 1])

                arc = tuple(sorted((id1, id2)))

                if arc not in arcs:
                    arcs.append(arc)

        return 0, noeuds, arcs
class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        noeuds = {0: t.get_entree()}
        arcs = []
        print("Configuration manuelle du réseau")
        t.afficher()
        print("L'entrée est le premier noeud : 0")
        print("Positions des clients :", t.get_clients())

        while True:
            print("\nRéseau actuel :")
            print("Noeuds :", noeuds)
            print("Liaisons :", arcs)
            t.afficher()
            print("\nNoeuds actuels :", noeuds)
            saisie = input("Ajouter un noeud (ligne colonne) ou 'fin' : ")

            if saisie.lower() == "fin":
                break

            try:
                ligne, colonne = map(int, saisie.split())
            except ValueError:
                print("Saisie invalide. Exemple attendu : 2 10")
                continue

            if not (0 <= ligne < t.hauteur and 0 <= colonne < t.largeur):
                print("Ces coordonnées sont en dehors du terrain.")
                continue

            if (ligne, colonne) in noeuds.values():
                print("Un noeud existe déjà à cet endroit.")
                continue

            nouvel_id = max(noeuds) + 1
            noeuds[nouvel_id] = (ligne, colonne)

            print("Noeud ajouté :", nouvel_id)
            print("Noeuds disponibles pour une liaison :")
            

            for identifiant, position in noeuds.items():
                if identifiant != nouvel_id:
                    print(f"{identifiant} : {position}")

            while True:
                saisie_liaison = input(
                    "Identifiant du noeud à relier (ou 'fin' pour terminer) : "
                )

                if saisie_liaison.lower() == "fin":
                    break

                try:
                    id_voisin = int(saisie_liaison)
                except ValueError:
                    print("Saisis un identifiant valide.")
                    continue

                if id_voisin not in noeuds or id_voisin == nouvel_id:
                    print("Ce noeud n'existe pas.")
                    continue

                position_voisin = noeuds[id_voisin]
                distance = (
                    abs(position_voisin[0] - ligne)
                    + abs(position_voisin[1] - colonne)
                )

                if distance != 1:
                    print("Les deux noeuds doivent être sur des cases voisines.")
                    continue

                arc = tuple(sorted((nouvel_id, id_voisin)))

                if arc not in arcs:
                    arcs.append(arc)
                    print("Liaison ajoutée :", arc)
                else:
                    print("Cette liaison existe déjà.")

        return 0, noeuds, arcs
    


