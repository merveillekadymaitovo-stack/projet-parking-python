"""
Module de test : test_voiture
=============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la création et l’état initial de la classe :class:`Voiture`.
"""

from model.voiture import Voiture


def test_creation_voiture():
    """Cas nominal — Création d’une voiture valide."""
    # Given / When
    voiture = Voiture("AB-123-CD", 1.8, 4.0)

    # Then
    assert voiture.immatriculation == "AB-123-CD"
    assert voiture.hauteur == 1.8
    assert voiture.longueur == 4.0


def test_etat_initial_voiture():
    """Cas limite — Une voiture n’est pas garée à la création."""
    # Given
    voiture = Voiture("AB-999-ZZ", 2.0, 5.0)

    # Then
    assert voiture.estDansParking is False
