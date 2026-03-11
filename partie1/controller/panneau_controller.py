# controller/panneau_controller.py
"""Contrôleur gérant l'affichage du nombre de places disponibles."""

class PanneauController:
    """
    Le panneau d'affichage montre le nombre de places restantes.
    Ce contrôleur encapsule la logique pour mettre à jour cet affichage.
    """

    def __init__(self, panneau):
        """
        Args:
            panneau (PanneauAffichage): Instance du modèle PanneauAffichage
        """
        self._panneau = panneau

    def mettre_a_jour(self, nb_places_disponibles):
        """
        Met à jour le panneau d'affichage avec le nombre de places disponibles.

        Args:
            nb_places_disponibles (int): Nombre de places restant dans le parking
        """
        self._panneau.afficher(nb_places_disponibles)

    def get_places_affichees(self):
        """
        Permet de lire la valeur affichée (utile pour les tests).

        Returns:
            int: Nombre de places affichées sur le panneau
        """
        return self._panneau.nb_places_affichees
