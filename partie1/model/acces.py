# model/acces.py
"""Module représentant un accès du parking."""

class Acces:
    """Représente un accès du parking avec ses équipements."""
    
    def __init__(self, id_acces, nom):
        """
        Initialise un accès.
        
        Args:
            id_acces (int): Identifiant de l'accès
            nom (str): Nom de l'accès
        """
        from model.camera import Camera
        from model.borne import Borne
        from model.teleporteur import Teleporteur
        from model.panneau_affichage import PanneauAffichage
        
        self._id = id_acces
        self._nom = nom
        self._camera = Camera(f"CAM-{id_acces}")
        self._borne = Borne(f"BRN-{id_acces}")
        self._teleporteurs = [
            Teleporteur(f"TEL-{id_acces}-1"),
            Teleporteur(f"TEL-{id_acces}-2")
        ]
        self._panneau = PanneauAffichage(f"PAN-{id_acces}", nom)
    
    @property
    def id(self):
        return self._id
    
    @property
    def nom(self):
        return self._nom
    
    @property
    def camera(self):
        return self._camera
    
    @property
    def borne(self):
        return self._borne
    
    @property
    def teleporteurs(self):
        return self._teleporteurs
    
    @property
    def panneau(self):
        return self._panneau
    
    def obtenir_teleporteur_disponible(self):
        """
        Trouve un téléporteur disponible.
        
        Returns:
            Teleporteur: Un téléporteur disponible ou None
        """
        for teleporteur in self._teleporteurs:
            if not teleporteur.actif:
                return teleporteur
        return None
    
    def __str__(self):
        return f"Acces({self._nom})"