from model.camera import Camera
from model.parking import Parking
from model.borne_paiement import BornePaiement
from model.teleporteur import Teleporteur

from controller.acces_controller import AccesController
from controller.sortie_controller import SortieController
from controller.panneau_controller import PanneauController
from controller.teleporteur_controller import TeleporteurController

from view.menu_view import MenuView


def main():
    # -----------------------------
    # MODELES
    # -----------------------------
    parking = Parking()
    parking.initialiser_places_defaut()

    camera = Camera("CAM1")
    borne = BornePaiement("B1")
    teleporteur = Teleporteur()

    # -----------------------------
    # CONTROLLERS
    # -----------------------------
    panneau_controller = PanneauController(parking)
    teleporteur_controller = TeleporteurController(teleporteur)

    acces_controller = AccesController(
        camera=camera,
        parking=parking,
        borne_paiement=borne,
        teleporteur=teleporteur_controller,
        panneau_controller=panneau_controller
    )

    sortie_controller = SortieController(
        parking=parking,
        teleporteur=teleporteur_controller,
        panneau_controller=panneau_controller
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    menu = MenuView(
        acces_controller=acces_controller,
        sortie_controller=sortie_controller,
        panneau_controller=panneau_controller
    )

    menu.afficher_menu()


if __name__ == "__main__":
    main()
