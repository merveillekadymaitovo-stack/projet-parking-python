# model/service.py
"""Module représentant les services du parking."""

class Service:
    """Représente un service proposé par le parking."""
    
    def __init__(self, code, nom, description, tarif):
        """
        Initialise un service.
        
        Args:
            code (str): Code du service
            nom (str): Nom du service
            description (str): Description
            tarif (float): Tarif du service
        """
        self._code = code
        self._nom = nom
        self._description = description
        self._tarif = tarif
    
    @property
    def code(self):
        return self._code
    
    @property
    def nom(self):
        return self._nom
    
    @property
    def description(self):
        return self._description
    
    @property
    def tarif(self):
        return self._tarif
    
    def __str__(self):
        return f"{self._nom} ({self._code}) - {self._tarif}€"


# Services prédéfinis
SERVICES_DISPONIBLES = {
    "livraison": Service("LIV", "Livraison", "Livraison du véhicule à une adresse", 15.0),
    "entretien": Service("ENT", "Entretien", "Entretien du véhicule", 50.0),
    "maintenance": Service("MAIN", "Maintenance", "Maintenance du véhicule", 80.0)
}