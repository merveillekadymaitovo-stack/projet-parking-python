"""
Module parking
==============

Représente le parking principal du système DreamPark (PARTIE 2).
Gère les places, leur occupation et la gestion des tickets.
"""

import json
from pathlib import Path


class Parking:
    """Gère l'ensemble des places du parking DreamPark."""

    _instance = None  # Singleton (optionnel)

    def __init__(self, nom="DreamPark"):
        self._nom = nom
        self._places = []
        self._nb_places_totales = 0
        self._nb_places_disponibles = 0
        self._tickets = []  # gestion des tickets (PARTIE 2)

    # -------------------------------------------------------
    # SINGLETON
    # -------------------------------------------------------

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls._instance = Parking()
        return cls._instance

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def nom(self):
        return self._nom

    @property
    def places(self):
        return self._places

    @property
    def tickets(self):
        return self._tickets

    @property
    def nb_places_totales(self):
        return self._nb_places_totales

    @property
    def nb_places_disponibles(self):
        return self._nb_places_disponibles

    # -------------------------------------------------------
    # GESTION DES PLACES
    # -------------------------------------------------------

    def ajouter_place(self, place):
        self._places.append(place)
        self._nb_places_totales += 1
        if place.est_disponible():
            self._nb_places_disponibles += 1

    def est_plein(self):
        return self._nb_places_disponibles == 0

    def affecter_place(self, voiture):
        if self.est_plein():
            return None

        for place in self._places:
            if place.est_disponible() and place.est_compatible(voiture):
                place.occuper(voiture)
                self._nb_places_disponibles -= 1
                return place

        return None

    def liberer_place(self, place_id: str) -> bool:
        for place in self._places:
            if place.id == place_id and place.occupee:
                place.liberer()
                self._nb_places_disponibles += 1
                return True
        return False

    def trouver_place_par_id(self, place_id):
        for place in self._places:
            if place.id == place_id:
                return place
        return None

    # -------------------------------------------------------
    # INITIALISATION DES PLACES (TESTS)
    # -------------------------------------------------------

    def initialiser_places_defaut(self):
        """Crée un ensemble de places par défaut (40 petites + 5 grandes)."""

        #  Import intelligent : fonctionne dans PARTIE 2 et PARTIE 3
        try:
            from model.place import Place
        except ModuleNotFoundError:
            from partie2.model.place import Place

        self._places = []
        self._nb_places_totales = 0
        self._nb_places_disponibles = 0

        # Niveau 0 — 20 places standard
        for i in range(1, 21):
            self.ajouter_place(Place(f"P0-{i:02d}", i, 0, 5.0, 2.0))

        # Niveau 1 — 20 places standard
        for i in range(1, 21):
            self.ajouter_place(Place(f"P1-{i:02d}", i, 1, 5.0, 2.0))

        # Niveau 0 — 5 places grandes
        for i in range(21, 26):
            self.ajouter_place(Place(f"P0-{i:02d}", i, 0, 6.0, 2.5))

    # -------------------------------------------------------
    # GESTION DES TICKETS
    # -------------------------------------------------------

    def ajouter_ticket(self, ticket):
        self._tickets.append(ticket)

    def supprimer_ticket(self, ticket):
        if ticket in self._tickets:
            self._tickets.remove(ticket)

    def trouver_ticket_actif(self, immatriculation):
        for ticket in self._tickets:
            if ticket.immatriculation == immatriculation and ticket.est_actif():
                return ticket
        return None

    # -------------------------------------------------------
    #  SAUVEGARDE / CHARGEMENT JSON (PARTIE 3)
    # -------------------------------------------------------

    def sauvegarder(self, fichier="parking.json"):
        data = {
            "places": [p.to_dict() for p in self._places],
            "tickets": [t.to_dict() for t in self._tickets],
        }

        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    @staticmethod
    def charger(fichier="parking.json"):

        #  Import intelligent : PARTIE 2 + PARTIE 3
        try:
            from model.place import Place
            from model.ticket import Ticket
        except ModuleNotFoundError:
            from partie2.model.place import Place
            from partie2.model.ticket import Ticket

        if not Path(fichier).exists():
            return Parking()

        with open(fichier, "r", encoding="utf-8") as f:
            data = json.load(f)

        parking = Parking()

        # Places
        for p in data.get("places", []):
            parking._places.append(Place.from_dict(p))

        # Tickets
        for t in data.get("tickets", []):
            parking._tickets.append(Ticket.from_dict(t))

        # Recalcul des compteurs
        parking._nb_places_totales = len(parking._places)
        parking._nb_places_disponibles = sum(
            1 for p in parking._places if not p.occupee
        )

        return parking
