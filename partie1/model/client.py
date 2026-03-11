

# model/client.py
"""Module représentant un client du parking."""

class Client:
    """Classe de base pour un client."""
    
    def __init__(self, nom, prenom, telephone):
        """
        Initialise un client.
        
        Args:
            nom (str): Nom du client
            prenom (str): Prénom du client
            telephone (str): Numéro de téléphone
        """
        self._nom = nom
        self._prenom = prenom
        self._telephone = telephone
    
    @property
    def nom(self):
        return self._nom
    
    @property
    def prenom(self):
        return self._prenom
    
    @property
    def telephone(self):
        return self._telephone
    
    def est_abonne(self):
        """Indique si le client est un abonné."""
        return False
    
    def __str__(self):
        return f"Client({self._nom} {self._prenom})"


class Visiteur(Client):
    """Représente un visiteur occasionnel."""
    
    def __init__(self, nom="Anonyme", prenom="", telephone=""):
        super().__init__(nom, prenom, telephone)


class Abonne(Client):
    """Représente un client abonné."""
    
    def __init__(self, nom, prenom, telephone, numero_carte, services=None):
        """
        Initialise un abonné.
        
        Args:
            nom (str): Nom de l'abonné
            prenom (str): Prénom de l'abonné
            telephone (str): Numéro de téléphone
            numero_carte (str): Numéro de carte d'abonnement
            services (list): Liste des services souscrits
        """
        super().__init__(nom, prenom, telephone)
        self._numero_carte = numero_carte
        self._services = services if services else []
    
    @property
    def numero_carte(self):
        return self._numero_carte
    
    @property
    def services(self):
        return self._services
    
    def est_abonne(self):
        return True
    
    def ajouter_service(self, service):
        """Ajoute un service à l'abonnement."""
        if service not in self._services:
            self._services.append(service)
    
    def __str__(self):
        return f"Abonné({self._nom} {self._prenom}, Carte:{self._numero_carte})"