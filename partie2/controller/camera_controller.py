"""
Module camera_controller
========================

Contrôleur de la caméra du parking DreamPark (Partie 2).

Rôle :
- Orchestrer l’utilisation de la caméra
- Ne contenir AUCUNE logique métier
- Fournir un point d’accès unique aux données du véhicule
"""

from model.camera import Camera
from model.voiture import Voiture


class CameraController:
    """Contrôleur de la caméra d’entrée."""

    def __init__(self, camera: Camera):
        """
        Initialise le contrôleur avec une caméra.

        Parameters
        ----------
        camera : Camera
            Instance du modèle Camera.
        """
        self._camera = camera

    # --------------------------------------------------
    # USE CASE : CAPTURE VÉHICULE
    # --------------------------------------------------

    def capturer_vehicule(
        self,
        immatriculation: str,
        longueur: float,
        hauteur: float
    ) -> Voiture:
        """
        Capture un véhicule entrant via la caméra.

        Returns
        -------
        Voiture
        """
        return self._camera.capturer_infos(
            immatriculation=immatriculation,
            longueur=longueur,
            hauteur=hauteur
        )

    # --------------------------------------------------
    # COMPATIBILITÉ TESTS
    # --------------------------------------------------

    def capturer_voiture(self, voiture: Voiture) -> Voiture:
        """
        Capture directe d’un objet Voiture (tests unitaires).
        """
        return self._camera.capturer_voiture(voiture)

    def __str__(self):
        return "CameraController"
