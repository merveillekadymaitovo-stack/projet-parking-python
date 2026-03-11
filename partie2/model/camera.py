# model/camera.py
"""
Module représentant une caméra de détection.
La caméra est placée à l’entrée du parking DreamPark.
Elle détecte automatiquement les informations du véhicule entrant.
"""

import random
from model.voiture import Voiture


class Camera:
    """Caméra de détection des véhicules à l’entrée du parking."""

    def __init__(self, id_camera="CAM-1"):
        """
        Initialise une caméra.

        Args:
            id_camera (str): Identifiant de la caméra
        """
        self._id = id_camera

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def id(self):
        return self._id

    # -------------------------------------------------------
    # CAPTURE
    # -------------------------------------------------------

    def prendre_photo(self) -> bool:
        """
        Simule la prise de photo du véhicule.

        Returns:
            bool: True si la capture est réussie
        """
        print(f"[CAMÉRA {self._id}] Photo prise.")
        return True

    def capturer_infos_vehicule(self) -> Voiture:
        """
        Capture automatiquement les informations du véhicule.
        Les données sont simulées de manière aléatoire.

        Returns:
            Voiture: Véhicule détecté
        """
        immatriculation = self._generer_immatriculation()
        longueur = round(random.uniform(3.5, 5.5), 2)
        hauteur = round(random.uniform(1.4, 2.3), 2)

        voiture = Voiture(immatriculation, longueur, hauteur)

        print(
            f"[CAMÉRA {self._id}] Véhicule détecté : "
            f"{immatriculation} (L={longueur}m, H={hauteur}m)"
        )

        return voiture

    def capturer_voiture(self, voiture: Voiture) -> Voiture:
        """
        Capture directe d’un objet Voiture.
        Utile pour les tests unitaires et scénarios contrôlés.

        Args:
            voiture (Voiture): Véhicule déjà instancié

        Returns:
            Voiture
        """
        print(f"[CAMÉRA {self._id}] Capture directe : {voiture}")
        return voiture

    # -------------------------------------------------------
    # UTILITAIRES
    # -------------------------------------------------------

    def _generer_immatriculation(self) -> str:
        """
        Génère une immatriculation aléatoire (format FR : AA-123-AA).

        Returns:
            str
        """
        lettres1 = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        chiffres = ''.join(random.choices('0123456789', k=3))
        lettres2 = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        return f"{lettres1}-{chiffres}-{lettres2}"

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        return f"Caméra({self._id})"

    def __repr__(self):
        return self.__str__()
