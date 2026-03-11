# partie3/model/statistiques.py
from datetime import datetime, timedelta
from collections import Counter
from typing import List, Dict, Optional


class Statistiques:
    """
    Classe de calcul des statistiques à partir du parking (partie2).
    Elle suppose que le parking dispose :
      - d'une collection de tickets
      - éventuellement d'une collection de places
    """

    def __init__(self, parking):
        """
        :param parking: instance de Parking (partie2.model.parking.Parking)
        """
        self.parking = parking

    # --- Utilitaires internes ---

    def _tickets(self) -> List:
        """
        Retourne la liste des tickets du parking.
        On centralise ici au cas où la structure change.
        """
        # Adaptation possible: self.parking.tickets ou self.parking._tickets
        return list(getattr(self.parking, "tickets", getattr(self.parking, "_tickets", [])))

    def _places(self) -> List:
        """
        Retourne la liste des places du parking.
        """
        return list(getattr(self.parking, "places", getattr(self.parking, "_places", [])))

    # --- Statistiques globales ---

    def total_passages(self) -> int:
        """
        Nombre total de tickets (entrées dans le parking).
        """
        return len(self._tickets())

    def _duree_ticket_heures(self, ticket) -> Optional[float]:
        """
        Retourne la durée d'un ticket en heures (float),
        ou None si la date de sortie est absente.
        On suppose:
          - ticket.date_entree : datetime
          - ticket.date_sortie : datetime ou None
        """
        date_entree = getattr(ticket, "date_entree", None)
        date_sortie = getattr(ticket, "date_sortie", None)
        if not isinstance(date_entree, datetime) or not isinstance(date_sortie, datetime):
            return None
        delta: timedelta = date_sortie - date_entree
        return delta.total_seconds() / 3600.0

    def duree_moyenne(self) -> float:
        """
        Durée moyenne de stationnement en heures (tickets clôturés uniquement).
        Retourne 0.0 si aucun ticket n'est complet.
        """
        durees = []
        for t in self._tickets():
            d = self._duree_ticket_heures(t)
            if d is not None and d >= 0:
                durees.append(d)
        if not durees:
            return 0.0
        return sum(durees) / len(durees)

    def montant_total(self) -> float:
        """
        Somme des montants payés pour tous les tickets.
        On suppose:
          - ticket.montant : float (0.0 si non payé)
        """
        total = 0.0
        for t in self._tickets():
            total += float(getattr(t, "montant", 0.0))
        return total

    # --- Répartition clients & services ---

    def repartition_clients(self) -> Dict[str, int]:
        """
        Répartition par type de client.
        On suppose:
          - ticket.client.type_client ou ticket.client_type ou ticket.type_client
        On essaie plusieurs conventions possibles.
        """
        compteur = Counter()
        for t in self._tickets():
            client = getattr(t, "client", None)
            type_client = None
            if client is not None:
                type_client = getattr(client, "type_client", None) or getattr(
                    client, "type", None
                )
            if type_client is None:
                # fallback: attribut direct sur le ticket
                type_client = getattr(t, "type_client", "inconnu")
            compteur[str(type_client)] += 1
        return dict(compteur)

    def repartition_services(self) -> Dict[str, int]:
        """
        Répartition des services utilisés.
        On suppose:
          - ticket.services : liste de services
          - chaque service a un attribut 'nom' ou est déjà une chaîne
        """
        compteur = Counter()
        for t in self._tickets():
            services = getattr(t, "services", []) or []
            for s in services:
                if hasattr(s, "nom"):
                    nom = str(getattr(s, "nom"))
                else:
                    nom = str(s)
                compteur[nom] += 1
        return dict(compteur)

    # --- Occupation du parking ---

    def taux_occupation(self) -> float:
        """
        Retourne un taux d'occupation estimé entre 0 et 1.

        Si le parking propose un nombre de places et un nombre de places occupées,
        on peut utiliser directement ces infos. Sinon, on estime:
          - nb_places_totales = len(places)
          - nb_places_occupees = len([p for p in places si p.occupee])
        """
        places = self._places()
        if not places:
            return 0.0

        nb_total = len(places)
        occupees = 0
        for p in places:
            occ = getattr(p, "occupee", getattr(p, "est_occupee", False))
            if callable(occ):
                occ = occ()
            if occ:
                occupees += 1

        return occupees / nb_total

    # --- Regroupement dans un seul rapport ---

    def construire_rapport(self) -> Dict:
        """
        Construit un dictionnaire complet des statistiques principales.
        """
        return {
            "total_passages": self.total_passages(),
            "duree_moyenne": self.duree_moyenne(),
            "montant_total": self.montant_total(),
            "repartition_clients": self.repartition_clients(),
            "repartition_services": self.repartition_services(),
            "taux_occupation": self.taux_occupation(),
        }
