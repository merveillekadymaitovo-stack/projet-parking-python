# partie3/controller/statistiques_controller.py
from typing import Dict
from partie3.model.statistiques import Statistiques


class StatistiquesController:
    """
    Contrôleur de haut niveau pour les statistiques.
    Il délègue le calcul au modèle Statistiques et renvoie
    un rapport prêt à être consommé par la vue.
    """

    def __init__(self, statistiques: Statistiques):
        """
        :param statistiques: instance de Statistiques
        """
        self._statistiques = statistiques

    def generer_rapport(self) -> Dict:
        """
        Retourne un dictionnaire structuré contenant les métriques
        principales à afficher.
        """
        return self._statistiques.construire_rapport()
