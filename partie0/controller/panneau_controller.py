"""
Module panneau_controller
=========================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`PanneauController`, représentant le
panneau d’affichage situé à l’entrée du parking DreamPark.

Contexte d’utilisation
----------------------
Le panneau affiche en temps réel :
    - le nombre de places disponibles,
    - des messages d’information (parking plein, maintenance, promotions).

Attributs
---------
parking : Parking
    Instance du parking associée au panneau.

Méthodes
--------
afficher_nb_places_disponibles() -> str
    Retourne le nombre de places disponibles sous forme de message.

Exemple
-------
>>> panneau = PanneauController(parking)
>>> panneau.afficher_nb_places_disponibles()
"Places disponibles : 48"
"""

class PanneauController:
    """Contrôleur du panneau d’affichage du parking."""

    def __init__(self, parking):
        """Initialise le panneau avec une référence au parking."""
        pass

    def afficher_nb_places_disponibles(self):
        """Retourne le message du nombre de places disponibles."""
        pass
