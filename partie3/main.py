# partie3/main.py

from partie2.model.parking import Parking
from partie3.model.statistiques import Statistiques
from partie3.controller.statistiques_controller import StatistiquesController
from partie3.controller.supervision_controller import SupervisionController
from partie3.view.supervision_view import SupervisionView


def charger_parking_depuis_partie2() -> Parking:
    """
    Charge le parking réel sauvegardé par la Partie 2.
    """
    try:
        #  On charge le vrai fichier JSON généré par la Partie 2
        return Parking.charger("partie2/parking.json")
    except Exception as e:
        print(f" Impossible de charger les données de la Partie 2 : {e}")
        return Parking()  # fallback propre


def main():
    # 1. Récupération du parking (partie 2)
    parking = charger_parking_depuis_partie2()

    # 2. Modèle de statistiques
    stats_model = Statistiques(parking)

    # 3. Contrôleurs
    stats_controller = StatistiquesController(stats_model)
    supervision_controller = SupervisionController(stats_controller)

    # 4. Vue
    view = SupervisionView()

    # 5. Récupération du rapport et affichage
    rapport = supervision_controller.obtenir_rapport_console()
    view.afficher_statistiques(rapport)


if __name__ == "__main__":
    main()
