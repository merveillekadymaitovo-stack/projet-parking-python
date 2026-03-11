"""
Module client
=============

Représente les clients du parking DreamPark (PARTIE 2).
"""

from model.abonnement import Abonnement


class Client:
    """Classe de base pour un client du parking."""

    def __init__(self, nom: str, prenom: str, telephone: str):
        self._nom = nom
        self._prenom = prenom
        self._telephone = telephone

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def nom(self):
        return self._nom

    @property
    def prenom(self):
        return self._prenom

    @property
    def telephone(self):
        return self._telephone

    @property
    def type_client(self):
        return "visiteur"

    # -------------------------------------------------------
    # COMPORTEMENT
    # -------------------------------------------------------

    def est_abonne(self) -> bool:
        """Indique si le client possède un abonnement."""
        return False

    def __str__(self):
        return f"Client({self._nom} {self._prenom})"


# ======================================================================
# VISITEUR
# ======================================================================

class Visiteur(Client):
    """Client occasionnel sans abonnement."""

    def __init__(self, nom="Anonyme", prenom="", telephone=""):
        super().__init__(nom, prenom, telephone)

    @property
    def type_client(self):
        return "visiteur"


# ======================================================================
# ABONNÉ
# ======================================================================

class Abonne(Client):
    """Client disposant d’un abonnement DreamPark."""

    def __init__(
        self,
        nom: str,
        prenom: str,
        telephone: str,
        numero_abonnement: str,
        type_abonnement: str = "standard",
        contrat=None
    ):
        super().__init__(nom, prenom, telephone)

        # Association directe avec l'objet Abonnement
        self._abonnement = Abonnement(
            numero=numero_abonnement,
            type_abonnement=type_abonnement,
            contrat=contrat
        )

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def abonnement(self) -> Abonnement:
        return self._abonnement

    @property
    def type_client(self):
        return "abonne"

    # -------------------------------------------------------
    # COMPORTEMENT
    # -------------------------------------------------------

    def est_abonne(self) -> bool:
        return True

    def a_place_garantie(self) -> bool:
        return self._abonnement.a_place_garantie()

    def teleporte_prioritaire(self) -> bool:
        return self._abonnement.teleporte_prioritaire()

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        return (
            f"Abonné({self._nom} {self._prenom}, "
            f"{self._abonnement.type_abonnement}, "
            f"#{self._abonnement.numero})"
        )
