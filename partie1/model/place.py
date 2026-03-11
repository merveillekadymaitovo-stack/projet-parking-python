# model/place.py
"""Module représentant une place de parking."""

class Place:
    """Représente une place de parking avec ses caractéristiques."""
    
    def __init__(self, id_place, numero, niveau, longueur, hauteur):
        """
        Initialise une place de parking.
        
        Args:
            id_place (str): Identifiant unique
            numero (int): Numéro de la place
            niveau (int): Niveau/étage de la place
            longueur (float): Longueur maximale en mètres
            hauteur (float): Hauteur maximale en mètres
        """
        self._id = id_place
        self._numero = numero
        self._niveau = niveau
        self._longueur = longueur
        self._hauteur = hauteur
        self._occupee = False
        self._voiture = None
    
    @property
    def id(self):
        return self._id
    
    @property
    def numero(self):
        return self._numero
    
    @property
    def niveau(self):
        return self._niveau
    
    @property
    def longueur(self):
        return self._longueur
    
    @property
    def hauteur(self):
        return self._hauteur
    
    @property
    def occupee(self):
        return self._occupee
    
    @property
    def voiture(self):
        return self._voiture
    
    def est_disponible(self):
        """Vérifie si la place est disponible."""
        return not self._occupee
    
    def est_compatible(self, voiture):
        """
        Vérifie si la place peut accueillir la voiture.
        
        Args:
            voiture (Voiture): La voiture à vérifier
            
        Returns:
            bool: True si compatible, False sinon
        """
        return (self._longueur >= voiture.longueur and 
                self._hauteur >= voiture.hauteur)
    
    def occuper(self, voiture):
        """
        Marque la place comme occupée par une voiture.
        
        Args:
            voiture (Voiture): La voiture qui occupe la place
        """
        if self._occupee:
            raise ValueError(f"La place {self._id} est déjà occupée")
        
        self._occupee = True
        self._voiture = voiture
    
    def liberer(self):
        """Libère la place."""
        self._occupee = False
        self._voiture = None
    
    def __str__(self):
        statut = "Occupée" if self._occupee else "Libre"
        return f"Place({self._numero}, Niveau:{self._niveau}, {statut})"