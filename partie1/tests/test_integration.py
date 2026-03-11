# tests/test_integration.py

import pytest

from model.acces import Acces
from model.parking import Parking
from model.place import Place
from model.voiture import Voiture
from model.client import Visiteur, Abonne

from controller.camera_controller import CameraController
from controller.parking_controller import ParkingController
from controller.borne_controller import BorneController
from controller.panneau_controller import PanneauController
from controller.acces_controller import AccesController


@pytest.fixture
def parking():
    """Parking simple avec 3 places compatibles."""
    p = Parking("INTEG-PARK")

    p.ajouter_place(Place("P1", 1, 0, 5.0, 2.0))
    p.ajouter_place(Place("P2", 2, 0, 5.0, 2.0))
    p.ajouter_place(Place("P3", 3, 0, 6.0, 2.5))

    return p


@pytest.fixture
def acces():
    """Accès avec caméra, borne, téléporteurs, panneau."""
    return Acces(1, "AccèsIntégration")


@pytest.fixture
def controllers(acces, parking):
    """Tous les contrôleurs nécessaires initialisés autour de cet accès."""
    
    camera_ctrl = CameraController(acces.camera)
    parking_ctrl = ParkingController(parking)
    borne_ctrl = BorneController(acces.borne)
    panneau_ctrl = PanneauController(acces.panneau)

    return camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl


# ----------------------------------------------------------------------
# TEST 1 : Scénario nominal complet
# ----------------------------------------------------------------------

def test_integration_scenario_nominal(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    # On élimine la génération aléatoire de la caméra
    voiture = Voiture("TEST-000", 4.2, 1.8)
    acces.camera.capturer_infos_vehicule = lambda: voiture

    client = Visiteur("Test", "User", "0600000000")

    acces_ctrl = AccesController(
        acces,
        camera_ctrl,
        parking_ctrl,
        borne_ctrl,
        panneau_ctrl
    )

    ticket, place = acces_ctrl.se_garer(
        client,
        mode_paiement="CB",
        services=["livraison"]
    )

    # --- Vérifications globales ---
    assert ticket is not None
    assert place is not None
    assert place.occupee is True

    # Ticket correct
    assert ticket.immatriculation == "TEST-000"
    assert ticket.place_id == place.id
    assert ticket.type_client == "visiteur"
    
    # CORRECTION : Vérifier que le service "livraison" est présent
    assert "livraison" in ticket.services
    # OU plus précisément si vous savez que c'est le seul service :
    # assert ticket.services == ["livraison"]

    # Panneau mis à jour
    assert acces.panneau.nb_places_affichees == parking.nb_places_disponibles

    # Téléporteur actif -> inactif = OK
    assert any(t.actif is False for t in acces.teleporteurs)


# ----------------------------------------------------------------------
# TEST 2 : Deux véhicules successifs
# ----------------------------------------------------------------------

def test_integration_deux_vehicules(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    acces_ctrl = AccesController(
        acces, camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl
    )

    # --- Voiture 1 ---
    voiture1 = Voiture("AAA-111", 4.0, 1.7)
    acces.camera.capturer_infos_vehicule = lambda: voiture1
    client1 = Visiteur("A", "A", "0600001")

    ticket1, place1 = acces_ctrl.se_garer(client1)
    assert ticket1 is not None
    assert place1.occupee

    # --- Voiture 2 ---
    voiture2 = Voiture("BBB-222", 4.8, 1.9)
    acces.camera.capturer_infos_vehicule = lambda: voiture2
    client2 = Abonne("B", "B", "0600002", "ABN777")

    ticket2, place2 = acces_ctrl.se_garer(client2, services=["entretien"])
    assert ticket2 is not None
    assert place2.occupee
    assert ticket2.type_client == "abonne"
    
    # CORRECTION : Vérifier que le service "entretien" est présent
    assert "entretien" in ticket2.services
    # OU plus précisément si vous savez que c'est le seul service :
    # assert ticket2.services == ["entretien"]

    # Après 2 voitures, 2 places doivent être occupées
    assert parking.nb_places_disponibles == 1


# ----------------------------------------------------------------------
# TEST 3 : Parking plein
# ----------------------------------------------------------------------

def test_integration_parking_plein(acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    # Parking fictif plein (aucune place ajoutée)
    parking_ctrl._parking._nb_places_disponibles = 0

    voiture = Voiture("FULL-999", 4.5, 1.8)
    acces.camera.capturer_infos_vehicule = lambda: voiture
    client = Visiteur("X", "Y", "0609090909")

    acces_ctrl = AccesController(
        acces, camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl
    )

    ticket, msg = acces_ctrl.se_garer(client)

    assert ticket is None
    assert msg == "Aucune place compatible disponible"