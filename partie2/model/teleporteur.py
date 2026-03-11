"""
Module teleporteur
==================

Représente le système physique de téléportation du parking DreamPark.
Le téléporteur déplace une voiture vers une place attribuée.
Aucune logique métier ici : uniquement le comportement réel.
"""

class Teleporteur:
    """Téléporteur physique du parking DreamPark."""

    def __init__(self, id_teleporteur="T1"):
        """
        Initialise un téléporteur.

        Args:
            id_teleporteur (str): Identifiant du téléporteur
        """
        self._id = id_teleporteur
        self._actif = False

    # --------------------------------------------------
    # ÉTAT
    # --------------------------------------------------
    @property
    def id(self):
        return self._id

    @property
    def actif(self):
        return self._actif

    def est_disponible(self):
        """Indique si le téléporteur est libre."""
        return not self._actif

    # --------------------------------------------------
    # MÉTHODE ATTENDUE PAR LE TEST
    # --------------------------------------------------
    def teleporter_voiture(self, voiture, place):
        """
        Téléporte une voiture vers une place donnée.
        Retourne un message confirmant l'opération.
        """
        if self._actif:
            raise RuntimeError("Téléporteur déjà en cours d'utilisation")

        self._actif = True

        #  La place devient occupée
        place.occuper(voiture)

        #  Le test attend un message contenant immatriculation + id de la place
        msg = (
            f"Voiture {voiture.immatriculation} téléportée "
            f"vers la place {place.id}"
        )

        self._actif = False
        return msg

    # --------------------------------------------------
    # MÉTHODE ORIGINALE (optionnelle)
    # --------------------------------------------------
    def teleporter(self, voiture, place):
        """Version alternative, conservée si utilisée ailleurs."""
        if self._actif:
            raise RuntimeError("Téléporteur déjà en cours d'utilisation")

        self._actif = True
        print(f" Téléportation de {voiture.immatriculation} vers {place.id}...")

        place.occuper(voiture)

        self._actif = False
        return True

    # --------------------------------------------------
    # REPRÉSENTATION
    # --------------------------------------------------
    def __str__(self):
        etat = "actif" if self._actif else "disponible"
        return f"Téléporteur({self._id}, {etat})"
