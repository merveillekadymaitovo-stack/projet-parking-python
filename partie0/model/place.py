"""
Module place
============
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`Place`, représentant une place
de stationnement dans **DreamPark**.

Contexte d’utilisation
----------------------
Chaque place est identifiée par :
    - un numéro,
    - un niveau,
    - ses dimensions (longueur, hauteur),
    - son état (libre ou occupée).

Une place est attribuée à une voiture compatible. L’identifiant
unique est construit à partir du niveau et du numéro (ex. 'A1').

Attributs
---------
numero : int
    Numéro de la place.
niveau : str
    Niveau du parking (ex. 'A', 'B').
longueur : float
    Longueur maximale acceptée.
hauteur : float
    Hauteur maximale acceptée.
estLibre : bool
    Indique si la place est disponible.

Méthodes
--------
identifiant() -> str
    Retourne l’identifiant unique (ex. 'B5').
est_libre() -> bool
    Retourne True si la place est libre.

Exemple
-------
>>> p = Place(5, 'B', 5.0, 2.0)
>>> p.identifiant()
'B5'
>>> p.est_libre()
True
"""

class Place:
    """Classe représentant une place de stationnement dans DreamPark."""

    def __init__(self, numero, niveau, longueur, hauteur):
        """Initialise une place avec ses caractéristiques principales."""
        pass

    def identifiant(self):
        """Retourne l’identifiant unique de la place (niveau + numéro)."""
        pass

    def est_libre(self):
        """Retourne True si la place est disponible."""
        pass
