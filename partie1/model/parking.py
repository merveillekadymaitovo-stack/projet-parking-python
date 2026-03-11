# model/parking.py
"""Module représentant le parking principal."""

import json
from pathlib import Path

class Parking:
    """Gère l'ensemble des places du parking DreamPark."""
    
    def __init__(self, nom="DreamPark"):
        """
        Initialise le parking.
        
        Args:
            nom (str): Nom du parking
        """
        self._nom = nom
        self._places = []
        self._nb_places_totales = 0
        self._nb_places_disponibles = 0
    
    @property
    def nom(self):
        return self._nom
    
    @property
    def places(self):
        return self._places
    
    @property
    def nb_places_totales(self):
        return self._nb_places_totales
    
    @property
    def nb_places_disponibles(self):
        return self._nb_places_disponibles
    
    def ajouter_place(self, place):
        """Ajoute une place au parking."""
        self._places.append(place)
        self._nb_places_totales += 1
        if place.est_disponible():
            self._nb_places_disponibles += 1
    
    def est_plein(self):
        """Vérifie si le parking est plein."""
        return self._nb_places_disponibles == 0
    
    def affecter_place(self, voiture):
        """
        Trouve et affecte une place compatible pour la voiture.
        
        Args:
            voiture (Voiture): La voiture à garer
            
        Returns:
            Place: La place affectée ou None si aucune place disponible
        """
        if self.est_plein():
            return None
        
        # Recherche d'une place compatible
        for place in self._places:
            if place.est_disponible() and place.est_compatible(voiture):
                return place
        
        return None
    
    def garer_voiture(self, voiture, place):
        """
        Gare une voiture dans une place.
        
        Args:
            voiture (Voiture): La voiture à garer
            place (Place): La place où garer
        """
        if not place.est_disponible():
            raise ValueError("La place n'est pas disponible")
        
        place.occuper(voiture)
        self._nb_places_disponibles -= 1
    
    def liberer_place(self, place_id):
        """
        Libère une place par son identifiant.
        
        Args:
            place_id (str): Identifiant de la place
            
        Returns:
            bool: True si libérée, False sinon
        """
        for place in self._places:
            if place.id == place_id and place.occupee:
                place.liberer()
                self._nb_places_disponibles += 1
                return True
        return False
    
    def trouver_place_par_id(self, place_id):
        """Trouve une place par son identifiant."""
        for place in self._places:
            if place.id == place_id:
                return place
        return None
    
    def initialiser_places_defaut(self):
        """Initialise le parking avec des places par défaut."""
        from model.place import Place
        
        # Niveau 0 - Places standards
        for i in range(1, 21):
            place = Place(f"P0-{i:02d}", i, 0, 5.0, 2.0)
            self.ajouter_place(place)
        
        # Niveau 1 - Places standards
        for i in range(1, 21):
            place = Place(f"P1-{i:02d}", i, 1, 5.0, 2.0)
            self.ajouter_place(place)
        
        # Niveau 0 - Places SUV/Van
        for i in range(21, 26):
            place = Place(f"P0-{i:02d}", i, 0, 6.0, 2.5)
            self.ajouter_place(place)
    
    def sauvegarder_etat(self, fichier="data/parking_state.json"):
        """Sauvegarde l'état du parking dans un fichier JSON."""
        Path("data").mkdir(exist_ok=True)
        
        etat = {
            "nom": self._nom,
            "nb_places_totales": self._nb_places_totales,
            "nb_places_disponibles": self._nb_places_disponibles,
            "places": [
                {
                    "id": p.id,
                    "numero": p.numero,
                    "niveau": p.niveau,
                    "longueur": p.longueur,
                    "hauteur": p.hauteur,
                    "occupee": p.occupee,
                    "voiture": {
                        "immatriculation": p.voiture.immatriculation,
                        "longueur": p.voiture.longueur,
                        "hauteur": p.voiture.hauteur
                    } if p.voiture else None
                }
                for p in self._places
            ]
        }
        
        with open(fichier, 'w', encoding='utf-8') as f:
            json.dump(etat, f, indent=2, ensure_ascii=False)
    
    def charger_etat(self, fichier="data/parking_state.json"):
        """Charge l'état du parking depuis un fichier JSON."""
        from .place import Place
        from .voiture import Voiture
        
        try:
            with open(fichier, 'r', encoding='utf-8') as f:
                etat = json.load(f)
            
            self._places = []
            self._nb_places_totales = 0
            self._nb_places_disponibles = 0
            
            for p_data in etat["places"]:
                place = Place(
                    p_data["id"],
                    p_data["numero"],
                    p_data["niveau"],
                    p_data["longueur"],
                    p_data["hauteur"]
                )
                
                if p_data["occupee"] and p_data["voiture"]:
                    voiture = Voiture(
                        p_data["voiture"]["immatriculation"],
                        p_data["voiture"]["longueur"],
                        p_data["voiture"]["hauteur"]
                    )
                    place.occuper(voiture)
                
                self.ajouter_place(place)
            
            return True
        except FileNotFoundError:
            return False
    
    def __str__(self):
        return f"Parking {self._nom}: {self._nb_places_disponibles}/{self._nb_places_totales} places disponibles"
