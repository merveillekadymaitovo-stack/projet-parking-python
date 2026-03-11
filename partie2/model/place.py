"""
Module représentant une place de parking.
"""

class Place:
    """Représente une place de parking avec ses caractéristiques."""

    def __init__(self, id_place, numero, niveau, longueur, hauteur):
        self._id = id_place
        self._numero = numero
        self._niveau = niveau
        self._longueur = longueur
        self._hauteur = hauteur
        self._occupee = False
        self._voiture = None

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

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

    # -------------------------------------------------------
    # MÉTHODES ATTENDUES PAR LES TESTS
    # -------------------------------------------------------

    def est_disponible(self) -> bool:
        """Retourne True si la place n'est pas occupée."""
        return not self._occupee

    def est_compatible(self, voiture) -> bool:
        """
        Vérifie si la voiture peut entrer dans la place.
        Tests attendent :
        - longueur voiture <= longueur place
        - hauteur voiture <= hauteur place
        """
        return (
            voiture.longueur <= self._longueur
            and voiture.hauteur <= self._hauteur
        )

    def occuper(self, voiture):
        """Occupe la place avec une voiture."""
        self._occupee = True
        self._voiture = voiture

    def liberer(self):
        """Libère la place."""
        self._occupee = False
        self._voiture = None

    # -------------------------------------------------------
    # SERIALISATION / DESERIALISATION
    # -------------------------------------------------------

    def to_dict(self) -> dict:
        """Convertit l'objet Place en dictionnaire pour sauvegarde JSON."""
        return {
            "id": self._id,
            "numero": self._numero,
            "niveau": self._niveau,
            "longueur": self._longueur,
            "hauteur": self._hauteur,
            "occupee": self._occupee,
        }

    @staticmethod
    def from_dict(data: dict) -> "Place":
        """Reconstruit une Place à partir d'un dictionnaire JSON."""
        place = Place(
            data["id"],
            data["numero"],
            data["niveau"],
            data["longueur"],
            data["hauteur"],
        )
        place._occupee = data.get("occupee", False)
        return place

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        etat = "occupée" if self._occupee else "libre"
        return f"Place {self._id} (n°{self._numero}, niveau {self._niveau}) – {etat}"
