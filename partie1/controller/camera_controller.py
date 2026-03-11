# controller/camera_controller.py
"""Contrôleur gérant la capture d'informations via la caméra."""

class CameraController:
    """
    Le CameraController encapsule les fonctions de la caméra réelle.
    Il délègue au modèle Camera la génération des informations véhicule.
    """

    def __init__(self, camera):
        """
        Args:
            camera (Camera): Instance du modèle Camera
        """
        self._camera = camera

    def prendre_photo(self):
        """
        Déclenche une capture photo (simulation dans le modèle).
        Returns:
            bool: True si la photo a été prise.
        """
        return self._camera.prendre_photo()

    def capturer_vehicule(self):
        """
        Capture les informations du véhicule (immatriculation, longueur, hauteur).
        Utilise directement la méthode du modèle Camera.

        Returns:
            Voiture: Une instance générée par la caméra.
        """
        return self._camera.capturer_infos_vehicule()
