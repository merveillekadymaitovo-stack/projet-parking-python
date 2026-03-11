# partie3/controller/supervision_controller.py
from typing import Dict
from partie3.controller.statistiques_controller import StatistiquesController


class SupervisionController:
    """
    Contrôleur de supervision.
    Il ajoute éventuellement des couches supplémentaires
    (choix du format, export HTML/JSON, etc.).
    """

    def __init__(self, stats_controller: StatistiquesController):
        self._stats_controller = stats_controller

    def obtenir_rapport_console(self) -> Dict:
        """
        Rapports destinés à l'affichage console.
        Pour l'instant, on se contente de renvoyer le rapport brut.
        """
        return self._stats_controller.generer_rapport()

    def obtenir_rapport_html(self) -> Dict:
        """
        Point d'extension pour générer plus tard un rapport HTML
        (partie 4 par exemple).
        Actuellement identique à console.
        """
        return self._stats_controller.generer_rapport()
