"""
Module de test : test_teleporteur
=================================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie le comportement de la classe :class:`Teleporteur`,
composant chargé de placer les véhicules dans le parking.
"""

from model.teleporteur import Teleporteur
from model.voiture import Voiture
from model.place import Place
from model.placement import Placement


def test_creation_teleporteur():
    """Cas nominal — Création d’un téléporteur opérationnel."""
    # Given / When
    teleporteur = Teleporteur("T1", True)

    # Then
    assert teleporteur.identifiant == "T1"
    assert teleporteur.estDisponible is True


def test_teleportation_reussie():
    """Cas nominal — Téléportation d’une voiture vers une place libre."""
    # Given
    teleporteur = Teleporteur("T2", True)
    voiture = Voiture("AB-123-CD", 1.8, 4.0)
    place = Place(1, "A", 5.0, 2.0)

    # When
    resultat = teleporteur.teleporter(voiture, place)

    # Then
    assert isinstance(resultat, Placement)
    assert resultat.voiture == voiture
    assert resultat.place == place


def test_teleportation_place_occupee():
    """Cas limite — Téléportation impossible si la place est occupée."""
    # Given
    teleporteur = Teleporteur("T3", True)
    voiture = Voiture("CD-456-EF", 1.8, 4.0)
    place = Place(1, "A", 5.0, 2.0)
    place.estLibre = False

    # When
    resultat = teleporteur.teleporter(voiture, place)

    # Then
    assert resultat is None


def test_teleporteur_indisponible():
    """Cas d’erreur — Téléporteur en panne ou non disponible."""
    # Given
    teleporteur = Teleporteur("T4", False)
    voiture = Voiture("GH-789-IJ", 1.8, 4.0)
    place = Place(1, "A", 5.0, 2.0)

    # When
    resultat = teleporteur.teleporter(voiture, place)

    # Then
    assert resultat is None
