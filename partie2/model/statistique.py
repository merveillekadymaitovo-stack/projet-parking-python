"""
Module statistique
==================

Fournit des statistiques globales sur le parking DreamPark :
- occupation
- services
- abonnements
- fréquentation
"""

from collections import Counter
from datetime import datetime


class Statistique:
    """Centralise les statistiques du parking DreamPark."""

    def __init__(self):
        self._entrees = 0
        self._sorties = 0
        self._tickets = []
        self._services_utilises = Counter()
        self._abonnements = Counter()
        self._historique = []

    # --------------------------------------------------
    # ENREGISTREMENTS
    # --------------------------------------------------
    def enregistrer_entree(self, ticket):
        """Enregistre une entrée dans le parking."""
        self._entrees += 1
        self._tickets.append(ticket)

        # services
        for service in ticket.services:
            self._services_utilises[service.nom] += 1

        # type client
        self._abonnements[ticket.type_client] += 1

        self._historique.append({
            "type": "entrée",
            "ticket": ticket.numero,
            "date": datetime.now()
        })

    def enregistrer_sortie(self, ticket):
        """Enregistre une sortie du parking."""
        self._sorties += 1
        self._historique.append({
            "type": "sortie",
            "ticket": ticket.numero,
            "date": datetime.now()
        })

    # --------------------------------------------------
    # STATISTIQUES SIMPLES
    # --------------------------------------------------
    @property
    def nb_entrees(self):
        return self._entrees

    @property
    def nb_sorties(self):
        return self._sorties

    @property
    def nb_tickets(self):
        return len(self._tickets)

    def taux_rotation(self):
        """Ratio entrées / sorties."""
        if self._sorties == 0:
            return 0
        return round(self._entrees / self._sorties, 2)

    # --------------------------------------------------
    # SERVICES
    # --------------------------------------------------
    def services_les_plus_utilises(self, top=3):
        """Retourne les services les plus utilisés."""
        return self._services_utilises.most_common(top)

    # --------------------------------------------------
    # CLIENTS
    # --------------------------------------------------
    def repartition_clients(self):
        """Retourne la répartition visiteurs / abonnés."""
        return dict(self._abonnements)

    # --------------------------------------------------
    # HISTORIQUE
    # --------------------------------------------------
    def dernieres_actions(self, n=5):
        """Retourne les dernières actions enregistrées."""
        return self._historique[-n:]

    # --------------------------------------------------
    # AFFICHAGE CONSOLE
    # --------------------------------------------------
    def afficher_console(self):
        """Affichage lisible pour la console."""
        print("\n STATISTIQUES DREAMPARK")
        print("-" * 40)
        print(f"Entrées totales : {self.nb_entrees}")
        print(f"Sorties totales : {self.nb_sorties}")
        print(f"Tickets émis   : {self.nb_tickets}")
        print(f"Taux rotation  : {self.taux_rotation()}")

        print("\nServices les plus utilisés :")
        for service, nb in self.services_les_plus_utilises():
            print(f" - {service} : {nb}")

        print("\nRépartition clients :")
        for type_client, nb in self.repartition_clients().items():
            print(f" - {type_client} : {nb}")

        print("\nDernières actions :")
        for action in self.dernieres_actions():
            print(f" - {action['type']} | Ticket {action['ticket']} | {action['date']}")

    # --------------------------------------------------
    # DEBUG / REPRÉSENTATION
    # --------------------------------------------------
    def __str__(self):
        return (
            f"Statistique(entrees={self._entrees}, "
            f"sorties={self._sorties}, tickets={len(self._tickets)})"
        )
