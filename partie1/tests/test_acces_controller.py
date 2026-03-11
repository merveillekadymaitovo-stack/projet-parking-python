# tests/test_acces_controller.py

import pytest

from model.acces import Acces
from model.client import Visiteur, Abonne
from model.parking import Parking
from model.place import Place
from model.voiture import Voiture
from model.service import SERVICES_DISPONIBLES

from controller.camera_controller import CameraController
from controller.parking_controller import ParkingController
from controller.borne_controller import BorneController
from controller.panneau_controller import PanneauController
from controller.acces_controller import AccesController


# ----------------------------------------------------------------------
# FIXTURES UTILES
# ----------------------------------------------------------------------

@pytest.fixture
def parking():
    p = Parking("TEST-PARKING")
    p.ajouter_place(Place("P1", 1, 0, 5.0, 2.0))
    p.ajouter_place(Place("P2", 2, 0, 5.0, 2.0))
    return p


@pytest.fixture
def acces():
    return Acces(1, "Accès Test")


@pytest.fixture
def controllers(acces, parking):
    """
    Initialise tous les contrôleurs autour de l'accès.
    NOTE : la caméra génère aléatoirement une voiture.
           Pour stabiliser les tests, on injecte une voiture manuelle.
    """

    # --- On prépare une caméra contrôlée ---
    camera_controller = CameraController(acces.camera)

    # --- Parking controller ---
    parking_controller = ParkingController(parking)

    # --- Borne controller ---
    borne_controller = BorneController(acces.borne)

    # --- Panneau controller ---
    panneau_controller = PanneauController(acces.panneau)

    return camera_controller, parking_controller, borne_controller, panneau_controller


# ----------------------------------------------------------------------
# TEST 1 : SCENARIO NOMINAL
# ----------------------------------------------------------------------

def test_se_garer_scenario_nominal(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    # On force une voiture stable pour éviter l'aléatoire de la caméra
    voiture = Voiture("TEST-111", 4.0, 1.8)
    acces.camera.capturer_infos_vehicule = lambda: voiture  # override stable

    # Client visiteur
    client = Visiteur("Jean", "Dupont", "0612345678")

    acces_controller = AccesController(
        acces,
        camera_ctrl,
        parking_ctrl,
        borne_ctrl,
        panneau_ctrl
    )

    ticket, place = acces_controller.se_garer(
        client,
        mode_paiement="CB",
        services=["livraison"]
    )

    # --- Vérifications ---
    assert ticket is not None
    assert place is not None
    assert place.occupee
    assert ticket.immatriculation == "TEST-111"
    assert ticket.place_id == place.id

    # Service appliqué - CORRECTION : vérifier que le service est présent
    assert "livraison" in ticket.services
    # OU plus précisément si vous savez que c'est le seul service :
    # assert ticket.services == ["livraison"]

    # Panneau d'affichage mis à jour
    assert acces.panneau.nb_places_affichees == parking.nb_places_disponibles


# ----------------------------------------------------------------------
# TEST 2 : AUCUNE PLACE COMPATIBLE
# ----------------------------------------------------------------------

def test_aucune_place_compatible(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    # Parking : places trop petites
    parking.places[0]._longueur = 2.0
    parking.places[1]._longueur = 2.0

    voiture = Voiture("BIGCAR-999", 5.0, 2.0)
    acces.camera.capturer_infos_vehicule = lambda: voiture

    client = Visiteur("Paul", "Martin", "0700000000")

    acces_controller = AccesController(
        acces, camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl
    )

    ticket, msg = acces_controller.se_garer(client)

    assert ticket is None
    assert msg == "Aucune place compatible disponible"


# ----------------------------------------------------------------------
# TEST 3 : AUCUN TÉLÉPORTEUR DISPONIBLE
# ----------------------------------------------------------------------

def test_aucun_teleporteur_disponible(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    # On force une voiture stable
    voiture = Voiture("CAR-555", 4.0, 1.8)
    acces.camera.capturer_infos_vehicule = lambda: voiture

    # Rendre tous les téléporteurs actifs (occupés)
    for t in acces.teleporteurs:
        t._actif = True

    client = Visiteur("Marc", "Duval", "0604040404")

    acces_controller = AccesController(
        acces, camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl
    )

    ticket, msg = acces_controller.se_garer(client)

    assert ticket is None
    assert msg == "Aucun téléporteur disponible"


# ----------------------------------------------------------------------
# TEST 4 : CLIENT ABONNÉ (aucune priorité spéciale en partie 1)
# ----------------------------------------------------------------------

def test_client_abonne(parking, acces, controllers):
    camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl = controllers

    voiture = Voiture("VIP-123", 4.0, 1.8)
    acces.camera.capturer_infos_vehicule = lambda: voiture

    client = Abonne("Alice", "Premium", "0688888888", "ABN999")

    acces_controller = AccesController(
        acces, camera_ctrl, parking_ctrl, borne_ctrl, panneau_ctrl
    )

    ticket, place = acces_controller.se_garer(
        client,
        mode_paiement="CB"
    )

    # Vérifications
    assert ticket is not None
    assert ticket.type_client == "abonne"
    assert place.occupee
    # Optionnel : vérifier qu'aucun service n'a été ajouté
    # assert ticket.services == []  # Aucun service demandé